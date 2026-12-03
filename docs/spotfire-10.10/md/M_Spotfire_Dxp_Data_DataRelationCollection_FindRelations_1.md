# DataRelationCollectionFindRelations Method (DataTable, Boolean)

| DataRelationCollectionFindRelations Method (DataTable, Boolean) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Finds all relations where a given data table is involved.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataRelationCollection Class](T_Spotfire_Dxp_Data_DataRelationCollection.md)FindRelations Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)