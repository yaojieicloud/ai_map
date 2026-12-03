# CustomVisualizationGetActiveDataTableReferenceTriggerCore Method

| CustomVisualizationGetActiveDataTableReferenceTriggerCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets a trigger that fires when the active data table changes.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomVisualization Class](T_Spotfire_Dxp_Application_Extension_CustomVisualization.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)