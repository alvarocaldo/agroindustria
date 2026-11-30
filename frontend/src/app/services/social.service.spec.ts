import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { SocialService } from './social.service';
import { environment } from '../../environments/environment';

describe('SocialService', () => {
  let service: SocialService;
  let httpMock: HttpTestingController;

  beforeEach(() => {
    TestBed.configureTestingModule({ providers: [provideHttpClient(), provideHttpClientTesting()] });
    service = TestBed.inject(SocialService);
    httpMock = TestBed.inject(HttpTestingController);
  });

  afterEach(() => httpMock.verify());

  it('registrarEntrega hace POST /social/entregas', () => {
    const body = { ID_Programa: 'PR1', ID_Beneficiario: 'B1', Raciones: 5, Fecha_Entrega: '2026-03-01' };
    service.registrarEntrega(body as any).subscribe((res) => expect(res.ID_Entrega).toBe('E1'));
    const req = httpMock.expectOne(`${environment.apiUrl}/social/entregas`);
    expect(req.request.method).toBe('POST');
    expect(req.request.body).toEqual(body);
    req.flush({ ...body, ID_Entrega: 'E1' });
  });
});
