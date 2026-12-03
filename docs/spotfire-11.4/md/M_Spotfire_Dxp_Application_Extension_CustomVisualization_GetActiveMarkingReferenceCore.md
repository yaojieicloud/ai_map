# CustomVisualizationGetActiveMarkingReferenceCore Method

| CustomVisualizationGetActiveMarkingReferenceCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the active marking.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual DataMarkingSelection GetActiveMarkingReferenceCore()
```

##### Return Value
Type:[DataMarkingSelection](T_Spotfire_Dxp_Data_DataMarkingSelection.md)The active marking, ornull.
## Remarks

---
The default implementation returnsnull.
This method should be overridden together with the GetActiveMarkingReferenceTriggerCore method to enable application features based on the active marking.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomVisualization Class](T_Spotfire_Dxp_Application_Extension_CustomVisualization.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)