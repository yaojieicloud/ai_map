# WorkerTModel, TItemGetServiceTService Method

| WorkerTModel, TItemGetServiceTService Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the service of the given type. This method provides access to

            services on the analysis application level and upwards.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkerTModel, TItem Class](T_Spotfire_Dxp_Framework_Threading_Worker_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)