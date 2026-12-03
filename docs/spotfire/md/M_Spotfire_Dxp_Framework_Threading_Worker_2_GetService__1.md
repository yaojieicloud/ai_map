# WorkerTModel, TItemGetServiceTService Method

| WorkerTModel, TItemGetServiceTService Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the service of the given type. This method provides access to

            services on the analysis application level and upwards.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public TService GetService<TService>() where TService : class
```

##### Type Parameters
TServiceThe type of the service to obtain.
##### Return Value
Type:TServiceThe service of typeTServiceornullif no such service is available.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkerTModel, TItem Class](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)