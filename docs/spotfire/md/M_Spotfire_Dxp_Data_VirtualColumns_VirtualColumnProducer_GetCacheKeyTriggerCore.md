# VirtualColumnProducerGetCacheKeyTriggerCore Method

| VirtualColumnProducerGetCacheKeyTriggerCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to provide a trigger that 

            fires when the settings in the producer changes so that a 

            result value returned for a given[VirtualValueRequest](T_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest.md)changes.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)