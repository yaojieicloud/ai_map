# AddRowsSettings Constructor (IDictionaryDataColumnSignature, DataColumnSignature, IEnumerableDataColumnSignature, String, String)

| AddRowsSettings Constructor (IDictionaryDataColumnSignature, DataColumnSignature, IEnumerableDataColumnSignature, String, String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)class.

            Settings for adding rows to a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)using

            the[AddRows(DataSource, AddRowsSettings)](M_Spotfire_Dxp_Data_DataTable_AddRows.md)method.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public AddRowsSettings( IDictionary<DataColumnSignature, DataColumnSignature> map, IEnumerable<DataColumnSignature> ignoredColumns, string rowSourceColumn, string newRowSourceValue )
```

##### Parameters
mapType:System.Collections.GenericIDictionary[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md),[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)A map matching columns from the original table to columns

            in the data source.ignoredColumnsType:System.Collections.GenericIEnumerable[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)Columns not included in the mapping or 

            the additional columns from the data source that should be ignored.rowSourceColumnType:SystemStringThe column in the table that

            should be used to indicate the source of the row. This column must

            be of the String DataType and not be mapped.newRowSourceValueType:SystemStringThe value that new elements in the

            row source column should get.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddRowsSettings Class](T_Spotfire_Dxp_Data_AddRowsSettings.md)AddRowsSettings Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)