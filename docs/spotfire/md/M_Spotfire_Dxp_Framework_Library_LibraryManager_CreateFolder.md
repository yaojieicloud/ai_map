# LibraryManagerCreateFolder Method

| LibraryManagerCreateFolder Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a folder with the specified folderName in the library. The folder is created under the 

            specified parentFolder.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LibraryManager Class](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)