import { TestBed } from '@angular/core/testing';
import { Router, provideRouter } from '@angular/router';
import { describe, it, expect, vi } from 'vitest';
import { roleGuard } from './role.guard';
import { AuthService } from '../auth/auth.service';
import { ToastService } from '../services/toast.service';

describe('roleGuard', () => {
  function setup(isAuthenticated: boolean, role: string | null = null) {
    const authMock = {
      isAuthenticated: vi.fn().mockReturnValue(isAuthenticated),
      hasAnyRole: vi.fn((roles: string[]) => (role ? roles.includes(role) : false)),
    };
    const toastMock = { error: vi.fn() };

    TestBed.configureTestingModule({
      providers: [
        provideRouter([]),
        { provide: AuthService, useValue: authMock },
        { provide: ToastService, useValue: toastMock },
      ],
    });

    return { authMock, toastMock, router: TestBed.inject(Router) };
  }

  it('redirige a login si no está autenticado', () => {
    const { router } = setup(false);
    const route: any = { data: { roles: ['ADMIN'] } };
    const result = TestBed.runInInjectionContext(() => roleGuard(route, { url: '/trazabilidad' } as any));
    expect(result.toString()).toBe(router.createUrlTree(['/login'], { queryParams: { returnUrl: '/trazabilidad' } }).toString());
  });

  it('permite acceso cuando rol está autorizado', () => {
    setup(true, 'ADMIN');
    const route: any = { data: { roles: ['ADMIN', 'GERENTE'] } };
    const result = TestBed.runInInjectionContext(() => roleGuard(route, { url: '/trazabilidad' } as any));
    expect(result).toBe(true);
  });

  it('bloquea rol no autorizado, muestra toast y redirige a inicio', () => {
    const { toastMock, router } = setup(true, 'RESP_SOCIAL');
    const route: any = { data: { roles: ['ADMIN', 'GERENTE'] } };
    const result = TestBed.runInInjectionContext(() => roleGuard(route, { url: '/trazabilidad' } as any));
    expect(toastMock.error).toHaveBeenCalledWith('No tiene permisos para acceder a este recurso');
    expect(result.toString()).toBe(router.createUrlTree(['/inicio']).toString());
  });
});
