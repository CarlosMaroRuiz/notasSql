## Aprendizaje obtenido

---

### Constraints

En SQL, un **constraint** es una **regla de integridad** asociada a una tabla, utilizada para garantizar la validez y coherencia de los datos.

**Tipos comunes de constraints:**

* `PRIMARY KEY` → Integridad de entidad
* `FOREIGN KEY` → Integridad referencial
* `UNIQUE` → Integridad de unicidad
* `CHECK` → Integridad de dominio

---

### `ADD CONSTRAINT <nombre>`

Al crear un `CHECK` (u otro constraint), es una buena práctica **asignarle un nombre explícito**.

**¿Por qué darle un nombre al constraint?**

* Permite **identificar fácilmente** la restricción
* Facilita su **eliminación o modificación**
* Mejora la **legibilidad de los errores** devueltos por la base de datos

Si no se especifica un nombre, MySQL genera uno automáticamente
(ejemplo: `cuentas_chk_1`).

Con un nombre explícito, los errores son más claros y el mantenimiento del esquema es más sencillo.

---

### Ejemplo

```sql
ALTER TABLE cuentas
ADD CONSTRAINT chk_cuentas_saldo_no_negativo
CHECK (saldo >= 0);
```

---

## ACID

ACID es un conjunto de **propiedades que garantizan la confiabilidad de las transacciones** en bases de datos.

---

### Atomicity (Atomicidad)

Una transacción es **todo o nada**.

* Todas las operaciones de la transacción se ejecutan completamente
* Si una falla, **ningún cambio se persiste**
* Se utiliza `ROLLBACK` ante errores

Ejemplo:

* Transferencia bancaria
* Si falla el débito o el crédito, la operación completa se revierte

---

### Consistency (Consistencia)

Consistency significa que **una transacción lleva a la base de datos de un estado válido a otro estado válido**.

Después de ejecutar una transacción:

* Todas las reglas del esquema deben cumplirse
* No puede existir ningún dato inválido
* Las restricciones definidas por la base de datos no pueden romperse

La consistencia se garantiza mediante:

* `PRIMARY KEY`
* `FOREIGN KEY`
* `UNIQUE`
* `CHECK`
* Tipos de datos

Si una regla se viola, la transacción falla y se ejecuta un `ROLLBACK`.

---

### Isolation (Aislamiento)

Isolation garantiza que **las transacciones concurrentes no interfieran entre sí**.

* Cada transacción se ejecuta como si fuera la única
* Los cambios no confirmados no son visibles a otras transacciones
* Se controla mediante niveles de aislamiento (`READ COMMITTED`, `REPEATABLE READ`, etc.)

---

### Durability (Durabilidad)

Durability garantiza que **una vez confirmada una transacción (`COMMIT`), los cambios persisten**, incluso ante fallos del sistema.

* Los datos confirmados no se pierden
* Se respaldan mediante mecanismos de logs y almacenamiento persistente

---

## Resumen

* Los **constraints** definen las reglas de integridad
* **Consistency** exige que esas reglas nunca se rompan
* **Atomicity** asegura todo o nada
* **Isolation** evita interferencias entre transacciones
* **Durability** garantiza persistencia

---

### clave

> **Las reglas viven en la base de datos, no en el código.
> ACID garantiza que esas reglas se respeten en cualquier transacción.**


