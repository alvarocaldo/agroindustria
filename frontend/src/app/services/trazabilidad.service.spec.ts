import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { TrazabilidadService } from './trazabilidad.service';
import { environment } from '../../environments/environment';

describe('TrazabilidadService', () => {
  let service: TrazabilidadService;
  let httpMock: HttpTestingController;

  beforeEach(() => {
    TestBed.configureTestingModule({ providers: [provideHttpClient(), provideHttpClientTesting()] });
    service = TestBed.inject(TrazabilidadService);
    httpMock = TestBed.inject(HttpTestingController);
  });

  afterEach(() => httpMock.verify());

  it('porPedido hace GET con id codificado', () => {
    service.porPedido('P/001').subscribe((rows) => expect(rows).toEqual([{ pedido: 'P/001' }]));
    const req = httpMock.expectOne(`${environment.apiUrl}/trazabilidad/pedido/P%2F001`);
    expect(req.request.method).toBe('GET');
    req.flush([{ pedido: 'P/001' }]);
  });
});
