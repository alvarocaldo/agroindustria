
# TestSprite AI Testing Report(MCP)

---

## 1️⃣ Document Metadata
- **Project Name:** frontend
- **Date:** 2026-11-29
- **Prepared by:** TestSprite AI Team

---

## 2️⃣ Requirement Validation Summary

#### Test TC001 Iniciar sesión y ver acceso según rol
- **Test Code:** [TC001_Iniciar_sesin_y_ver_acceso_segn_rol.py](./TC001_Iniciar_sesin_y_ver_acceso_segn_rol.py)
- **Test Error:** TEST BLOCKED

The login test could not be run because the login page remained blank and provided no visible form or controls. The home screen and role-filtered navigation could not be verified.

Observations:
- The `/login` page showed no visible content or interactive controls after waiting.
- The supplied credentials could not be entered because no username or password fields appeared.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/84e8bf82-6c34-4136-b6da-4e7c76669e48
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC002 Cerrar sesión desde el menú
- **Test Code:** [TC002_Cerrar_sesin_desde_el_men.py](./TC002_Cerrar_sesin_desde_el_men.py)
- **Test Error:** TEST BLOCKED

The session-ending test could not be run because the login screen did not render, so there was no way to sign in or access the application menu.

Observations:
- The page at `/login` remained blank after waiting.
- No username or password fields or interactive controls were visible.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/1b6293f8-961c-403f-9809-5be0629fbce8
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC003 Create a harvest and order through the protected shell
- **Test Code:** [TC003_Create_a_harvest_and_order_through_the_protected_shell.py](./TC003_Create_a_harvest_and_order_through_the_protected_shell.py)
- **Test Error:** TEST BLOCKED

The test could not be completed because the login page remained blank, so the protected application and its harvest and order registration flows could not be reached.

Observations:
- The login page showed no visible form or controls after waiting.
- The page had zero interactive elements.
- No harvest or order registrations were created or verified.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/5dc05ead-ae70-4966-a8c4-c554931bb7e2
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC004 Registrar una siembra completa
- **Test Code:** [TC004_Registrar_una_siembra_completa.py](./TC004_Registrar_una_siembra_completa.py)
- **Test Error:** TEST BLOCKED

The sowing creation test could not be run because the application displays a blank login page. No sowing form or registration confirmation was available to verify.

Observations:
- The `/login` page showed no visible content or interactive elements.
- Earlier waits on `/inicio` also left the page blank.
- No sowing record was created.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/571cf433-1190-40a9-813a-e883e6a2d59b
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC005 Create a commercial order with multiple details
- **Test Code:** [TC005_Create_a_commercial_order_with_multiple_details.py](./TC005_Create_a_commercial_order_with_multiple_details.py)
- **Test Error:** TEST BLOCKED

The commercial order test could not be run because the order-registration page is blank, with no visible form or controls. The order creation behavior was not reached.

Observations:
- The `/inicio` page remained blank after two waits.
- The `/comercial/pedidos/nuevo` page showed no interactive elements.
- Customer selection, order details, submission, and confirmation could not be checked.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/6edaba58-05f0-4934-a293-edeac47c9446
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC006 Mostrar validaciones al enviar credenciales incompletas
- **Test Code:** [TC006_Mostrar_validaciones_al_enviar_credenciales_incompletas.py](./TC006_Mostrar_validaciones_al_enviar_credenciales_incompletas.py)
- **Test Error:** TEST BLOCKED

The test could not be run because the login page remained blank, so the form could not be submitted.

Observations:
- The browser was on the `/login` page.
- After waiting, the page showed no visible controls or form fields.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/af2b0f3f-b79a-41d3-ae0f-287bf281a18d
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC007 Create a harvest for an existing sowing
- **Test Code:** [TC007_Create_a_harvest_for_an_existing_sowing.py](./TC007_Create_a_harvest_for_an_existing_sowing.py)
- **Test Error:** TEST BLOCKED

The harvest registration test could not be run because the registration screen is blank and provides no visible form or controls.

Observations:
- The harvest registration page remained empty after waiting.
- The page showed no interactive elements.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/5fcd2542-caae-4d92-84d1-3882a3779741
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC008 Register a social delivery successfully
- **Test Code:** [TC008_Register_a_social_delivery_successfully.py](./TC008_Register_a_social_delivery_successfully.py)
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/2796df58-f2fa-48b8-a095-67693476adbf
- **Status:** ✅ Passed
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC009 Find order traceability by code
- **Test Code:** [TC009_Find_order_traceability_by_code.py](./TC009_Find_order_traceability_by_code.py)
- **Test Error:** TEST BLOCKED

The traceability search could not be tested because the traceability page remained blank, with no visible order-code field or search controls.

Observations:
- The `/trazabilidad` page displayed no visible content or interactive elements.
- Waiting did not make the traceability screen appear.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/94986551-ac7d-48fb-b48e-bce17064daef
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC010 Registrar una siembra sin código manual
- **Test Code:** [TC010_Registrar_una_siembra_sin_cdigo_manual.py](./TC010_Registrar_una_siembra_sin_cdigo_manual.py)
- **Test Error:** TEST BLOCKED

The sowing registration behavior could not be tested because the registration page did not render.

Observations:
- The sowing registration page displayed a blank screen.
- No form fields or interactive controls were available.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/fc5b8d3b-f10e-40d3-9f20-ef1181e40649
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC011 Register a social delivery without entering a code
- **Test Code:** [TC011_Register_a_social_delivery_without_entering_a_code.py](./TC011_Register_a_social_delivery_without_entering_a_code.py)
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/15d5b76e-46e6-4668-af06-72109fe50e4e
- **Status:** ✅ Passed
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC012 Create a master record when permitted
- **Test Code:** [TC012_Create_a_master_record_when_permitted.py](./TC012_Create_a_master_record_when_permitted.py)
- **Test Error:** TEST BLOCKED

The master-record workflow could not be tested through the UI. The page remained blank, and the provided application context says master records are handled through the API rather than the UI.

Observations:
- The `/inicio` page showed no visible content or interactive controls after waiting.
- No master-data area, record list, or creation form was available in the browser.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/c145b1e3-f792-41ac-ac58-b7c10d5ba8f6
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC013 View grouped catalog options
- **Test Code:** [TC013_View_grouped_catalog_options.py](./TC013_View_grouped_catalog_options.py)
- **Test Error:** TEST FAILURE

The catalogs screen does not display grouped lookup data or options for multiple catalog types.

Observations:
- The /catalogos page is blank.
- No catalog groups, options, or interactive elements are visible.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/0d91727b-36a8-4d8d-93af-8d6c1eb20581
- **Status:** ❌ Failed
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC014 Ver la pantalla de inicio con accesos y resumen
- **Test Code:** [TC014_Ver_la_pantalla_de_inicio_con_accesos_y_resumen.py](./TC014_Ver_la_pantalla_de_inicio_con_accesos_y_resumen.py)
- **Test Error:** TEST FAILURE

The authenticated home screen did not display the expected welcome area, access shortcuts, or system summary.

Observations:
- The /inicio page remained blank after waiting.
- No interactive elements or home-screen content were visible.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/de9dd0f5-0389-4269-a268-164a101e16a9
- **Status:** ❌ Failed
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC015 Consultar datos de una persona con DNI válido
- **Test Code:** [TC015_Consultar_datos_de_una_persona_con_DNI_vlido.py](./TC015_Consultar_datos_de_una_persona_con_DNI_vlido.py)
- **Test Error:** TEST FAILURE

The DNI lookup could not be performed because no lookup screen or controls are available in the app.

Observations:
- The page at /inicio is blank.
- No DNI field, submit control, or person data is visible.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/9719be3f-de71-41a3-978e-3c7f4cbb6f50
- **Status:** ❌ Failed
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC016 Review a specific catalog group
- **Test Code:** [TC016_Review_a_specific_catalog_group.py](./TC016_Review_a_specific_catalog_group.py)
- **Test Error:** TEST BLOCKED

The catalog inspection could not be completed because the catalogs page remained blank, with no visible groups or options to inspect.

Observations:
- The `/catalogos` page showed no content or interactive controls.
- Waiting for the page to render did not reveal catalog groups or options.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/400320d6-f8e2-4fe9-ba8c-dbf15810d340
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC017 Show validation when required order data is missing
- **Test Code:** [TC017_Show_validation_when_required_order_data_is_missing.py](./TC017_Show_validation_when_required_order_data_is_missing.py)
- **Test Error:** TEST BLOCKED

The order validation test could not be run because the order registration page displayed no UI. No customer or order-detail fields or submit control were available, so validation feedback for missing information could not be checked.

Observations:
- The page at `/comercial/pedidos/nuevo` was blank.
- No text or interactive elements were visible.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/8849f3e0-a495-4d29-a462-a655b0fb64d8
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC018 Validar campos obligatorios en el registro de siembras
- **Test Code:** [TC018_Validar_campos_obligatorios_en_el_registro_de_siembras.py](./TC018_Validar_campos_obligatorios_en_el_registro_de_siembras.py)
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/1b22db1a-d9d4-4ee9-b691-c1430f036f82
- **Status:** ✅ Passed
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC019 Buscar persona con DNI tras limpiar un valor previo
- **Test Code:** [TC019_Buscar_persona_con_DNI_tras_limpiar_un_valor_previo.py](./TC019_Buscar_persona_con_DNI_tras_limpiar_un_valor_previo.py)
- **Test Error:** TEST FAILURE

The DNI lookup behavior could not be verified because no lookup screen or controls are available on the page.

Observations:
- The app remained on /inicio after waiting for it to load.
- The page was empty and showed no DNI field, submit action, or person data.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/28160513-b863-46a5-b47a-f123d63fcbaf
- **Status:** ❌ Failed
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC020 Reject an invalid order quantity
- **Test Code:** [TC020_Reject_an_invalid_order_quantity.py](./TC020_Reject_an_invalid_order_quantity.py)
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/18d2192a-d34f-4d99-b7d5-dfb2fbef270e
- **Status:** ✅ Passed
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC021 Block master creation when the role lacks permission
- **Test Code:** [TC021_Block_master_creation_when_the_role_lacks_permission.py](./TC021_Block_master_creation_when_the_role_lacks_permission.py)
- **Test Error:** TEST BLOCKED

The restricted master-record creation check could not be run — the app pages available in the browser remained blank, and no master-data creation interface was accessible. The access-denied response and absence of a created record therefore could not be verified. Test duration could not be measured.

Observations:
- Both `/inicio` and `/login` displayed blank pages with no interactive controls, including after waiting.
- The provided app context states that master-data operations are API-only, not available through the UI.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/01557a90-4c60-4a1f-ae4a-620ac8c990b5
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC022 Reject an invalid harvest quantity
- **Test Code:** [TC022_Reject_an_invalid_harvest_quantity.py](./TC022_Reject_an_invalid_harvest_quantity.py)
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/4575da45-0576-4519-bca7-7f4ab9f20737
- **Status:** ✅ Passed
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC023 Consultar persona después de corregir un DNI incompleto
- **Test Code:** [TC023_Consultar_persona_despus_de_corregir_un_DNI_incompleto.py](./TC023_Consultar_persona_despus_de_corregir_un_DNI_incompleto.py)
- **Test Error:** TEST FAILURE

The DNI lookup workflow could not be performed because no DNI lookup interface is available in the frontend. The observed page remained blank, so correcting an incomplete DNI and verifying returned person data were not possible. Per-case duration was not available.

Observations:
- The page at `/inicio` remained blank after waiting.
- No interactive elements or DNI lookup controls were visible.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/5ac5457c-5db0-41c7-a171-23916901fbd1
- **Status:** ❌ Failed
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC024 Show validation for missing or invalid traceability code
- **Test Code:** [TC024_Show_validation_for_missing_or_invalid_traceability_code.py](./TC024_Show_validation_for_missing_or_invalid_traceability_code.py)
- **Test Error:** TEST BLOCKED

The traceability validation test could not be run because the traceability screen is blank and provides no order-code field or search control. The case duration was not available from the browser session.

Observations:
- The browser reached the /trazabilidad route.
- The page showed no visible content or interactive elements.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/e47ee779-7b9f-4518-b5d1-767f6112a66f
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC025 Show validation when required delivery fields are missing
- **Test Code:** [TC025_Show_validation_when_required_delivery_fields_are_missing.py](./TC025_Show_validation_when_required_delivery_fields_are_missing.py)
- **Test Error:** TEST BLOCKED

The test could not be run because the social delivery registration page remained blank. The form and its required-field validation could not be reached.

Observations:
- The registration route displayed a blank page after waiting.
- No form fields or submit control were visible.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/07814b65-ac11-4e04-9761-556056e250b8
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC026 Mantener visible el resultado de una consulta de DNI
- **Test Code:** [TC026_Mantener_visible_el_resultado_de_una_consulta_de_DNI.py](./TC026_Mantener_visible_el_resultado_de_una_consulta_de_DNI.py)
- **Test Error:** TEST BLOCKED

The DNI lookup could not be tested because the application page remained blank and no lookup screen or controls were available. The provided test context also indicates that RENIEC is handled through the API rather than the UI.

Observations:
- The /inicio page remained blank after waiting.
- No interactive elements, DNI field, or lookup result section were visible.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/addc348d-ae7b-4388-aa29-df951ebd777d
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC027 Show validation for duplicate or invalid master data
- **Test Code:** [TC027_Show_validation_for_duplicate_or_invalid_master_data.py](./TC027_Show_validation_for_duplicate_or_invalid_master_data.py)
- **Test Error:** TEST BLOCKED

The master-data validation behavior could not be tested because master data is covered through the API and is not available in the UI. The current page is blank, with no visible controls to reach or submit a master-data form.

Observations:
- The browser opened `/inicio` and showed no interactive elements.
- The provided application context lists UI routes but states that master data is covered by API, not UI.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/3bdaddfc-d41e-4594-8a91-1816374edb4e
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---

#### Test TC028 Validar formato incorrecto de DNI
- **Test Code:** [TC028_Validar_formato_incorrecto_de_DNI.py](./TC028_Validar_formato_incorrecto_de_DNI.py)
- **Test Error:** TEST BLOCKED

The invalid-DNI validation check could not be run because no DNI lookup interface is available on the page.

Observations:
- The /inicio page remained blank after waiting.
- No DNI field, lookup button, validation message, or person data was visible.
- **Test Visualization and Result:** https://www.testsprite.com/dashboard-v3/o/12f766b1-8245-5e6b-bb6c-06b2c846bdf6/projects/mcp/5a7a17be-73cb-59ea-9d62-31f43ac004e6/test/c226665c-25d8-475d-9f6d-04647a121bba
- **Status:** BLOCKED
- **Analysis / Findings:** {{TODO:AI_ANALYSIS}}.
---


## 3️⃣ Coverage & Matching Metrics

- **17.86** of tests passed

| Requirement        | Total Tests | ✅ Passed | ❌ Failed  |
|--------------------|-------------|-----------|------------|
| ...                | ...         | ...       | ...        |
---


## 4️⃣ Key Gaps / Risks
{AI_GNERATED_KET_GAPS_AND_RISKS}
---