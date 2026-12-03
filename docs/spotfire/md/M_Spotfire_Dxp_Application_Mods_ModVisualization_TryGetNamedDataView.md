# ModVisualizationTryGetNamedDataView Method

| ModVisualizationTryGetNamedDataView Method | Spotfire 15.1 API Reference |
| --- | --- |
Try to get a named dataview.Namespace:[Spotfire.Dxp.Application.Mods](N_Spotfire_Dxp_Application_Mods.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetNamedDataView( string name, out ModDataViewVisualization namedDataView )
```

##### Parameters
nameType:SystemStringThe name as defined in the manifest.namedDataViewType:[Spotfire.Dxp.Application.ModsModDataViewVisualization](T_Spotfire_Dxp_Application_Mods_ModDataViewVisualization.md)The dataview, or null if the view does not exists.
##### Return Value
Type:BooleanTrueif the dataview was found, otherwisefalse.
## Version Information

---

##### 
Supported in: 14.7
## See Also

---

##### Reference
[ModVisualization Class](T_Spotfire_Dxp_Application_Mods_ModVisualization.md)[Spotfire.Dxp.Application.Mods Namespace](N_Spotfire_Dxp_Application_Mods.md)