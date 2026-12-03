# LibraryItemMetadataSettingsTryGetKeywords Method

| LibraryItemMetadataSettingsTryGetKeywords Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the keywords previously set by the SetKeywords method. Returnstrueand 

            assigns thekeywordsPropertyparameter if the keywords have previously 

            been set.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetKeywords( out LibraryItemProperty keywordsProperty )
```

##### Parameters
keywordsPropertyType:[Spotfire.Dxp.Framework.LibraryLibraryItemProperty](T_Spotfire_Dxp_Framework_Library_LibraryItemProperty.md)Will be assigned with the previously set keywords ornull.
##### Return Value
Type:Booleantrueif the keywords have previously been set.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LibraryItemMetadataSettings Class](T_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)