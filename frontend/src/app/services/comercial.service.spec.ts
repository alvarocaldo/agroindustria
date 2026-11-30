import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { ComercialService } from './comercial.service';
import { environment } from '../../environments/environment';

describe('ComercialService', () => {
  let service: ComercialService;
  let httpMock: HttpTestingController;

  beforeEach(() => {
    TestBed.configureTestingModule({ providers: [provideHttpClient(), provideHttpClientTesting()] });
    service = TestBed.inject(ComercialService);
    httpMock = TestBed.inject(HttpTestingController);
  });

  afterEach(() => httpMock.verify());

  it('registrarPedido hace POST /comercial/pedidos', () => {
    const body = { id_cliente: 'C1', detalles: [{ id_producto: 'P1', id_siembra: 'S1', cantidad: 2 }] };
    service.registrarPedido(body as any).subscribe((res) => expect(res.mensaje).toContain('Pedido'));
    const req = httpMock.expectOne(`${environment.apiUrl}/comercial/pedidos`);
    expect(req.request.method).toBe('POST');
    expect(req.request.body).toEqual(body);
    req.flush({ mensaje: 'Pedido registrado correctamente', resultado: { success: true, id_pedido: 'P1', mensaje: 'ok' } });
  });
});
