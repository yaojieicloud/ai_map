# WorkerFactoryTWorker, TModelGetItemKeyCore Method

| WorkerFactoryTWorker, TModelGetItemKeyCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to provide your item key.

            Must be overridden when a caching behavior is specified.

            This key normally maps to the properties you have to read

            from the[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)in[DoWorkCore(TModel, TItem)](M_Spotfire_Dxp_Framework_Threading_Worker_2_DoWorkCore.md).Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkerFactoryTWorker, TModel Class](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[WorkerFactoryGetCachingBehaviorCore](M_Spotfire_Dxp_Framework_Threading_WorkerFactory_GetCachingBehaviorCore.md)