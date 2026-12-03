# LibraryItemMetadataSettingsSetKeywords Method

| LibraryItemMetadataSettingsSetKeywords Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the keywords to associate with a library entry. 

            By default the keywords are not changed.

            The keywords set with this method will override any keywords specified by document properties when the document 

            is saved to the library.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void SetKeywords( params string[] keywords )
```

##### Parameters
keywordsType:SystemString
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If any of the specified keywords are null or empty. |

## Remarks

---
Calling this methods without any arguments will clear the keywords of a library item.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[LibraryItemMetadataSettings Class](T_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)