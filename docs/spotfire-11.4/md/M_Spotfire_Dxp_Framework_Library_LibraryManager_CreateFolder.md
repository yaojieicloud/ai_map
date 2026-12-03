# LibraryManagerCreateFolder Method

| LibraryManagerCreateFolder Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a folder with the specified folderName in the library. The folder is created under the 

            specified parentFolder.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public LibraryItem CreateFolder( LibraryItem parentFolder, string folderName, LibraryItemMetadataSettings metadataSettings )
```

##### Parameters
parentFolderType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The parent folder.folderNameType:SystemStringThe name of the folder.metadataSettingsType:[Spotfire.Dxp.Framework.LibraryLibraryItemMetadataSettings](T_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings.md)The metadata to associate with the library folder.
##### Return Value
Type:[LibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)An object describing the created library folder.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | If an error occurs in the communication with the library. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LibraryManager Class](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)