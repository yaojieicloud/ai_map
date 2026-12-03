# WorkerFactoryTWorker, TModelGetItemKeyCore Method

| WorkerFactoryTWorker, TModelGetItemKeyCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to provide your item key.

            Must be overridden when a caching behavior is specified.

            This key normally maps to the properties you have to read

            from the[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)in[DoWorkCore(TModel, TItem)](M_Spotfire_Dxp_Framework_Threading_Worker_2_DoWorkCore.md).Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual Object GetItemKeyCore( WorkItem workItem )
```

##### Parameters
workItemType:[Spotfire.Dxp.Framework.ThreadingWorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)The work item.
##### Return Value
Type:ObjectThe item key.
## Remarks

---
Allowed return types are:
- string
- int
- uint
- short
- ushort
- byte
- DateTime
- TimeSpan
- double
- float
- decimal
- long
- bool

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkerFactoryTWorker, TModel Class](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[WorkerFactoryGetCachingBehaviorCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_GetCachingBehaviorCore.md)