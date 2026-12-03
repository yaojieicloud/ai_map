# DataColumnCollectionFindAll Method (PredicateDataColumn)

| DataColumnCollectionFindAll Method (PredicateDataColumn) | Spotfire 15.1 API Reference |
| --- | --- |
Find all columns satisfying the Predicate.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IEnumerable<DataColumn> FindAll( Predicate<DataColumn> match )
```

##### Parameters
matchType:SystemPredicate[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The Predicate delegate that defines the conditions of the elements to search for.
##### Return Value
Type:IEnumerable[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The columns satisfying the Predicate.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)FindAll Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)