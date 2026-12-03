# DataRelationCollectionFindRelations Method (DataTable, Boolean)

| DataRelationCollectionFindRelations Method (DataTable, Boolean) | Spotfire 15.1 API Reference |
| --- | --- |
Finds all relations where a given data table is involved.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IList<DataRelation> FindRelations( DataTable dataTable, bool includeInvalidRelations )
```

##### Parameters
dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The data table.includeInvalidRelationsType:SystemBooleanTrue if invalid relations should be

            included in the result; otherwise, false.
##### Return Value
Type:IList[DataRelation](T_Spotfire_Dxp_Data_DataRelation.md)A list of data relations.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataRelationCollection Class](T_Spotfire_Dxp_Data_DataRelationCollection.md)FindRelations Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)