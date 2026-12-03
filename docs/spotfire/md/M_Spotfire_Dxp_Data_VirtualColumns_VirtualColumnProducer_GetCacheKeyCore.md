# VirtualColumnProducerGetCacheKeyCore Method

| VirtualColumnProducerGetCacheKeyCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Implement to return an object that serves as a cache key for the producer. The returned

            object should implement Equals so that it returns a different value for each model state

            that influences if the resultvalue returned for a given[VirtualValueRequest](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest.md)is different.

            The object should also implement GetHashCode to match that. This method will be called when[GetCacheKeyTriggerCore](M_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer_GetCacheKeyTriggerCore.md)fires.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual Object GetCacheKeyCore()
```

##### Return Value
Type:ObjectThe cache key
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)