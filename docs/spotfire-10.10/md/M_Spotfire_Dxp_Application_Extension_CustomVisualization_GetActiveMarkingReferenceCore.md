# CustomVisualizationGetActiveMarkingReferenceCore Method

| CustomVisualizationGetActiveMarkingReferenceCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the active marking.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CustomVisualization Class](T_Spotfire_Dxp_Application_Extension_CustomVisualization.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)