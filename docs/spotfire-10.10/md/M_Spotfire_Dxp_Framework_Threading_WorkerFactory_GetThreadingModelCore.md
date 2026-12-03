# WorkerFactoryGetThreadingModelCore Method

| WorkerFactoryGetThreadingModelCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Specifies the threading model of the[Worker](T_Spotfire_Dxp_Framework_Threading_Worker.md).

            Override this method to specify a threading model.

            Default is dedicated thread.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual ThreadingModel GetThreadingModelCore()
```

##### Return Value
Type:[ThreadingModel](T_Spotfire_Dxp_Framework_Threading_ThreadingModel.md)
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkerFactory Class](T_Spotfire_Dxp_Framework_Threading_WorkerFactory.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)WorkerFactory.ThreadingModel