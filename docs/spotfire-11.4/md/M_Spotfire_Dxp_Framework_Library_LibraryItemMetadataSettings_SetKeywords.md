# LibraryItemMetadataSettingsSetKeywords Method

| LibraryItemMetadataSettingsSetKeywords Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the keywords to associate with a library entry. 

            By default the keywords are not changed.

            The keywords set with this method will override any keywords specified by document properties when the document 

            is saved to the library.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LibraryItemMetadataSettings Class](T_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)