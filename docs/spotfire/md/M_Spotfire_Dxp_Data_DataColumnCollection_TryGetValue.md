# DataColumnCollectionTryGetValue Method

| DataColumnCollectionTryGetValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Try to get a column with a given name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)