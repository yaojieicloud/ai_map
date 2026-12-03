# DataTableExportDataToLibrary Method

| DataTableExportDataToLibrary Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Export the data in the data table as a data file in the library.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public LibraryItem ExportDataToLibrary( LibraryItem libraryItem, string title )
```

##### Parameters
libraryItemType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)This library item is either the folder where the data file

            should be stored or a data file to overwrite.titleType:SystemStringThe title of the file to store in the library.
##### Return Value
Type:[LibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The created library item.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)