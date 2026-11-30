import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { Router } from '@angular/router';
import { describe, it, expect, beforeEach, afterEach, vi } from 'vitest';
import { AuthService } from './auth.service';
import { environment } from '../../../environments/environment';

function makeJwt(payload: Record<string, unknown>): string {
  const header = btoa(JSON.stringify({ alg: 'HS256', typ: 'JWT' }))
    .replace(/\+/g, '-')
    .replace(/\//g, '_')
    .replace(/=+$/g, '');
  const body = btoa(JSON.stringify(payload))
    .replace(/\+/g, '-')
    .replace(/\//g, '_')
    .replace(/=+$/g, '');
  return `${header}.${body}.signature`;
}

describe('AuthService', () => {
  let service: AuthService;
  let httpMock: HttpTestingController;
  let router: { navigate: ReturnType<typeof vi.fn> };

  beforeEach(() => {
    localStorage.clear();
    router = { navigate: vi.fn().mockResolvedValue(true) };

    TestBed.configureTestingModule({
      providers: [
        provideHttpClient(),
        provideHttpClientTesting(),
        { provide: Router, useValue: router },
      ],
    });

    service = TestBed.inject(AuthService);
    httpMock = TestBed.inject(HttpTestingController);
  });

  afterEach(() => {
    httpMock.verify();
    localStorage.clear();
  });

  it('login envía form-urlencoded y guarda token', () => {
    const token = makeJwt({ ID_Usuario: 1, rol: 'ADMIN', nombre_completo: 'Admin', exp: Math.floor(Date.now() / 1000) + 3600 });

    service.login({ username: 'admin', password: 'secret' }).subscribe((res) => {
      expect(res.access_token).toBe(token);
    });

    const req = httpMock.expectOne(`${environment.apiUrl}/auth/login`);
    expect(req.request.method).toBe('POST');
    expect(req.request.headers.get('Content-Type')).toBe('application/x-www-form-urlencoded');
    expect(req.request.body).toContain('username=admin');
    expect(req.request.body).toContain('password=secret');
    req.flush({ access_token: token, token_type: 'bearer' });

    expect(service.token()).toBe(token);
    expect(localStorage.getItem('agroindustrial_ods2_token')).toBe(token);
    expect(service.isAuthenticated()).toBe(true);
    expect(service.role()).toBe('ADMIN');
  });

  it('decodifica usuario actual desde JWT válido', () => {
    const token = makeJwt({ ID_Usuario: 7, rol: 'GERENTE', nombre_completo: 'Gere', exp: Math.floor(Date.now() / 1000) + 3600 });
    localStorage.setItem('agroindustrial_ods2_token', token);

    // Recreate service to read token from storage
    TestBed.resetTestingModule();
    TestBed.configureTestingModule({
      providers: [provideHttpClient(), provideHttpClientTesting(), { provide: Router, useValue: router }],
    });
    const fresh = TestBed.inject(AuthService);

    expect(fresh.currentUser()?.ID_Usuario).toBe(7);
    expect(fresh.role()).toBe('GERENTE');
    expect(fresh.hasAnyRole(['ADMIN', 'GERENTE'])).toBe(true);
    expect(fresh.hasAnyRole(['RESP_SOCIAL'])).toBe(false);
  });

  it('token expirado invalida sesión', () => {
    const token = makeJwt({ ID_Usuario: 1, rol: 'ADMIN', nombre_completo: 'A', exp: Math.floor(Date.now() / 1000) - 10 });
    localStorage.setItem('agroindustrial_ods2_token', token);

    TestBed.resetTestingModule();
    TestBed.configureTestingModule({
      providers: [provideHttpClient(), provideHttpClientTesting(), { provide: Router, useValue: router }],
    });
    const fresh = TestBed.inject(AuthService);

    expect(fresh.isAuthenticated()).toBe(false);
    expect(fresh.currentUser()).toBeNull();
  });

  it('logout limpia token y navega por defecto', () => {
    const token = makeJwt({ ID_Usuario: 1, rol: 'ADMIN', nombre_completo: 'A', exp: Math.floor(Date.now() / 1000) + 3600 });
    localStorage.setItem('agroindustrial_ods2_token', token);

    TestBed.resetTestingModule();
    const router2 = { navigate: vi.fn().mockResolvedValue(true) };
    TestBed.configureTestingModule({
      providers: [provideHttpClient(), provideHttpClientTesting(), { provide: Router, useValue: router2 }],
    });
    const fresh = TestBed.inject(AuthService);
    expect(fresh.isAuthenticated()).toBe(true);

    fresh.logout();

    expect(fresh.token()).toBeNull();
    expect(localStorage.getItem('agroindustrial_ods2_token')).toBeNull();
    expect(router2.navigate).toHaveBeenCalledWith(['/login']);
  });
});
