# CustomVisualizationGetActiveDataTableReferenceTriggerCore Method

| CustomVisualizationGetActiveDataTableReferenceTriggerCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a trigger that fires when the active data table changes.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual Trigger GetActiveDataTableReferenceTriggerCore()
```

##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)A trigger.
## Remarks

---
The default implementation returns the[NeverTrigger](F_Spotfire_Dxp_Framework_DocumentModel_Trigger_NeverTrigger.md).
This method should be overridden together with the GetActiveDataTableReferenceCore method to enable application features based on the active data table.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomVisualization Class](T_Spotfire_Dxp_Application_Extension_CustomVisualization.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)