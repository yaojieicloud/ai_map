# DataColumnCollectionFindAll Method (PredicateDataColumn)

| DataColumnCollectionFindAll Method (PredicateDataColumn) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Find all columns satisfying the Predicate.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)FindAll Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)