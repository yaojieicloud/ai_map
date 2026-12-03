# SbdfLibraryDataSource Constructor

| SbdfLibraryDataSource Constructor | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[SbdfLibraryDataSource](T_Spotfire_Dxp_Data_Import_SbdfLibraryDataSource.md)class.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public SbdfLibraryDataSource( LibraryItem libraryItem )
```

##### Parameters
libraryItemType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The library item.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | IflibraryItemis null. |
| ArgumentException | IflibraryItemlibrary type is not a data file. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[SbdfLibraryDataSource Class](T_Spotfire_Dxp_Data_Import_SbdfLibraryDataSource.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)