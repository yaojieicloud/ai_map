# LibraryItemMetadataSettingsTryGetKeywords Method

| LibraryItemMetadataSettingsTryGetKeywords Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the keywords previously set by the SetKeywords method. Returnstrueand 

            assigns thekeywordsPropertyparameter if the keywords have previously 

            been set.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LibraryItemMetadataSettings Class](T_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)