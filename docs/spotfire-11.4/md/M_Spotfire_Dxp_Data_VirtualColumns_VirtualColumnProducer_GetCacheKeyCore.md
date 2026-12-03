# VirtualColumnProducerGetCacheKeyCore Method

| VirtualColumnProducerGetCacheKeyCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Implement to return an object that serves as a cache key for the producer. The returned

            object should implement Equals so that it returns a different value for each model state

            that influences if the resultvalue returned for a given[VirtualValueRequest](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest.md)is different.

            The object should also implement GetHashCode to match that. This method will be called when[GetCacheKeyTriggerCore](M_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer_GetCacheKeyTriggerCore.md)fires.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)