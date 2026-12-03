# DataRelationCollectionFindRelations Method (DataTable, Boolean)

| DataRelationCollectionFindRelations Method (DataTable, Boolean) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Finds all relations where a given data table is involved.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataRelationCollection Class](T_Spotfire_Dxp_Data_DataRelationCollection.md)FindRelations Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)