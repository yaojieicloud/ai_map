# LibraryItemMetadataSettingsSetKeywords Method

| LibraryItemMetadataSettingsSetKeywords Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the keywords to associate with a library entry. 

            By default the keywords are not changed.

            The keywords set with this method will override any keywords specified by document properties when the document 

            is saved to the library.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LibraryItemMetadataSettings Class](T_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)