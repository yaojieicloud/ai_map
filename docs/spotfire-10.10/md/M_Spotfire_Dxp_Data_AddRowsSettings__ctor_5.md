# AddRowsSettings Constructor (IDictionaryDataColumnSignature, DataColumnSignature, IEnumerableDataColumnSignature, String, String, String)

| AddRowsSettings Constructor (IDictionaryDataColumnSignature, DataColumnSignature, IEnumerableDataColumnSignature, String, String, String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)class.

            Settings for adding rows to a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)using

            the[AddRows(DataSource, AddRowsSettings)](M_Spotfire_Dxp_Data_DataTable_AddRows.md)method.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public AddRowsSettings( IDictionary<DataColumnSignature, DataColumnSignature> map, IEnumerable<DataColumnSignature> ignoredColumns, string rowSourceColumn, string newRowSourceValue, string originalRowSourceValue )
```

##### Parameters
mapType:System.Collections.GenericIDictionary[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md),[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)A map matching columns from the original table to columns

            in the data source.ignoredColumnsType:System.Collections.GenericIEnumerable[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)Columns not included in the mapping or 

            the additional columns from the data source that should be ignored.rowSourceColumnType:SystemStringThe column in the table that

            will be created to indicate the source of the rows.newRowSourceValueType:SystemStringThe value that new elements in the

            row source column should get.originalRowSourceValueType:SystemStringThe value that the existing elements

            in the row source column should get.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddRowsSettings Class](T_Spotfire_Dxp_Data_AddRowsSettings.md)AddRowsSettings Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)