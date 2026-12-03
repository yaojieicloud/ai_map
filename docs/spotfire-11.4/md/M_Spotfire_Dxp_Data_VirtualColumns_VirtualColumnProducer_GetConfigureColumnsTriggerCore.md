# VirtualColumnProducerGetConfigureColumnsTriggerCore Method

| VirtualColumnProducerGetConfigureColumnsTriggerCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Implement this method to provide a trigger that 

            fires when the output columns needs to be created or changed. This trigger should not include the inputs changing

            as that is added automatically by the framework.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected abstract Trigger GetConfigureColumnsTriggerCore()
```

##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)The trigger
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)