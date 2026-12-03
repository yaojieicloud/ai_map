# ModDataViewVisualizationAxis Method

| ModDataViewVisualizationAxis Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the axis with the specifiednamedeclared by this Mod Visualization, as

            defined in the mod-manifest.json, excluding the color axis.

            To access the color axis, use the ColorAxis property.Namespace:[Spotfire.Dxp.Application.Mods](N_Spotfire_Dxp_Application_Mods.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ModAxis Axis( string name )
```

##### Parameters
nameType:SystemStringThe name of the axis to get.
##### Return Value
Type:[ModAxis](T_Spotfire_Dxp_Application_Mods_ModAxis.md)An object representing the Mod Axis, or null.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7
## See Also

---

##### Reference
[ModDataViewVisualization Class](T_Spotfire_Dxp_Application_Mods_ModDataViewVisualization.md)[Spotfire.Dxp.Application.Mods Namespace](N_Spotfire_Dxp_Application_Mods.md)