# AddColumnsSettings Constructor (IDictionaryDataColumnSignature, DataColumnSignature, JoinType, IEnumerableDataColumnSignature, Boolean)

| AddColumnsSettings Constructor (IDictionaryDataColumnSignature, DataColumnSignature, JoinType, IEnumerableDataColumnSignature, Boolean) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)class.

            Settings for adding columns to a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)using

            the[AddColumns(DataSource, AddColumnsSettings)](M_Spotfire_Dxp_Data_DataTable_AddColumns.md)method.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public AddColumnsSettings( IDictionary<DataColumnSignature, DataColumnSignature> map, JoinType joinType, IEnumerable<DataColumnSignature> ignoredColumns, bool treatEmptyValuesAsEqual )
```

##### Parameters
mapType:System.Collections.GenericIDictionary[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md),[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)A map defining the join condition columns from the original data to columns

            in the added data.joinTypeType:[Spotfire.Dxp.DataJoinType](T_Spotfire_Dxp_Data_JoinType.md)The type of join to perform.ignoredColumnsType:System.Collections.GenericIEnumerable[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)Columns from the added data that are not included in the 

            mapping and should be ignored, i.e. not part of the resulting columns.treatEmptyValuesAsEqualType:SystemBooleantrueif empty values should be treated as equal when performing the join.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddColumnsSettings Class](T_Spotfire_Dxp_Data_AddColumnsSettings.md)AddColumnsSettings Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)