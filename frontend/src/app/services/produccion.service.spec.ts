import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { ProduccionService } from './produccion.service';
import { environment } from '../../environments/environment';

describe('ProduccionService', () => {
  let service: ProduccionService;
  let httpMock: HttpTestingController;

  beforeEach(() => {
    TestBed.configureTestingModule({
      providers: [provideHttpClient(), provideHttpClientTesting()],
    });
    service = TestBed.inject(ProduccionService);
    httpMock = TestBed.inject(HttpTestingController);
  });

  afterEach(() => httpMock.verify());

  it('listarSiembras hace GET /produccion/siembras', () => {
    service.listarSiembras().subscribe((rows) => expect(rows.length).toBe(1));
    const req = httpMock.expectOne(`${environment.apiUrl}/produccion/siembras`);
    expect(req.request.method).toBe('GET');
    req.flush([{ ID_Siembra: 'S1', ID_Lote: 'L1', ID_Variedad: 'V1', ID_Campana: 'C1', Fecha_Siembra: '2026-01-01', Fecha_Cosecha: null, Kg_Cosechados: null, activo: true }]);
  });

  it('registrarSiembra hace POST /produccion/siembras', () => {
    const body = { ID_Lote: 'L1', ID_Variedad: 'V1', ID_Campana: 'C1', Fecha_Siembra: '2026-01-01' };
    service.registrarSiembra(body as any).subscribe((res) => expect(res.ID_Siembra).toBe('S1'));
    const req = httpMock.expectOne(`${environment.apiUrl}/produccion/siembras`);
    expect(req.request.method).toBe('POST');
    expect(req.request.body).toEqual(body);
    req.flush({ ...body, ID_Siembra: 'S1', Fecha_Cosecha: null, Kg_Cosechados: null, activo: true });
  });

  it('registrarCosecha hace PATCH con id codificado', () => {
    const body = { fecha_cosecha: '2026-02-01', kg_cosechados: 10 };
    service.registrarCosecha('S/1', body).subscribe((res) => expect(res.mensaje).toBe('ok'));
    const req = httpMock.expectOne(`${environment.apiUrl}/produccion/siembras/S%2F1/cosecha`);
    expect(req.request.method).toBe('PATCH');
    expect(req.request.body).toEqual(body);
    req.flush({ mensaje: 'ok', resultado: {} });
  });
});
