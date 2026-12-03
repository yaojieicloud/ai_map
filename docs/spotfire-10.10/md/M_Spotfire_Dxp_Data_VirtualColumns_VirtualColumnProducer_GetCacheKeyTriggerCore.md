# VirtualColumnProducerGetCacheKeyTriggerCore Method

| VirtualColumnProducerGetCacheKeyTriggerCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to provide a trigger that 

            fires when the settings in the producer changes so that a 

            result value returned for a given[VirtualValueRequest](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest.md)changes.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual Trigger GetCacheKeyTriggerCore()
```

##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)The trigger.
## Remarks

---
The default implementation returns a trigger that never fires.

            The trigger returned will be combined with triggers that fire

            when the inputs change.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)