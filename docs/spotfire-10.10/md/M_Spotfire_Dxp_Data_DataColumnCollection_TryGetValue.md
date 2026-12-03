# DataColumnCollectionTryGetValue Method

| DataColumnCollectionTryGetValue Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Try to get a column with a given name.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)