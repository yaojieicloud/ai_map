# AddRowsSettings Constructor (IDictionaryDataColumnSignature, DataColumnSignature, IEnumerableDataColumnSignature, String, String, String)

| AddRowsSettings Constructor (IDictionaryDataColumnSignature, DataColumnSignature, IEnumerableDataColumnSignature, String, String, String) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)class.

            Settings for adding rows to a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)using

            the[AddRows(DataSource, AddRowsSettings)](M_Spotfire_Dxp_Data_DataTable_AddRows.md)method.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddRowsSettings Class](T_Spotfire_Dxp_Data_AddRowsSettings.md)AddRowsSettings Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)