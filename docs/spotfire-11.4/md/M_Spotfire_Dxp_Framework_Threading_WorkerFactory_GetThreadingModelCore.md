# WorkerFactoryGetThreadingModelCore Method

| WorkerFactoryGetThreadingModelCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Specifies the threading model of the[Worker](T_Spotfire_Dxp_Framework_Threading_Worker.md).

            Override this method to specify a threading model.

            Default is dedicated thread.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkerFactory Class](T_Spotfire_Dxp_Framework_Threading_WorkerFactory.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)WorkerFactory.ThreadingModel