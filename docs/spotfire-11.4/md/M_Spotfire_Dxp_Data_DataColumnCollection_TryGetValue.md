# DataColumnCollectionTryGetValue Method

| DataColumnCollectionTryGetValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Try to get a column with a given name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetValue( string name, out DataColumn dataColumn )
```

##### Parameters
nameType:SystemStringThe name of the column.dataColumnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The column will be assigned

            to this parameter if found.
##### Return Value
Type:BooleanTrue if the column was found in the collection and

            assigned todataColumnparameter, false

            otherwise.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)