# WorkerFactoryGetThreadingModelCore Method

| WorkerFactoryGetThreadingModelCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Specifies the threading model of the[Worker](T_Spotfire_Dxp_Framework_Threading_Worker.md).

            Override this method to specify a threading model.

            Default is dedicated thread.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkerFactory Class](T_Spotfire_Dxp_Framework_Threading_WorkerFactory.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)WorkerFactory.ThreadingModel