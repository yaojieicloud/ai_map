# ModManagerTryLoadVisualizationModFromLibrary Method

| ModManagerTryLoadVisualizationModFromLibrary Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to load a Visualization Mod from the specifiedlibraryItemin the library.Namespace:[Spotfire.Dxp.Application.Mods](N_Spotfire_Dxp_Application_Mods.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryLoadVisualizationModFromLibrary( LibraryItem libraryItem, out ModIdentifier modIdentifier, out Exception exception )
```

##### Parameters
libraryItemType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The item in the library representing a Visualization Mod.modIdentifierType:[Spotfire.Dxp.Application.ModsModIdentifier](T_Spotfire_Dxp_Application_Mods_ModIdentifier.md)The[ModIdentifier](T_Spotfire_Dxp_Application_Mods_ModIdentifier.md)for the Visualization Mod that has been loaded, or null.exceptionType:SystemExceptionThe exception that occured during load, or null.
##### Return Value
Type:Booleantrueif the Visualization Mod was successfully loaded,falseotherwise.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5
## See Also

---

##### Reference
[ModManager Class](T_Spotfire_Dxp_Application_Mods_ModManager.md)[Spotfire.Dxp.Application.Mods Namespace](N_Spotfire_Dxp_Application_Mods.md)