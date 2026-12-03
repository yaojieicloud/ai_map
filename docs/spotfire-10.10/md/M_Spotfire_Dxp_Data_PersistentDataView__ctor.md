# PersistentDataView Constructor

| PersistentDataView Constructor | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[PersistentDataView](T_Spotfire_Dxp_Data_PersistentDataView.md)class.

            Create a new persistent data view. This is a wrapper class

            around a[DataView](P_Spotfire_Dxp_Data_PersistentDataView_DataView.md)which performs the creation

            of the view and the serialization.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public PersistentDataView( string name, IList<string> columnExpressions, IList<DataColumn> groupByColumns, DataTable baseTable, DataSelection baseSelection )
```

##### Parameters
nameType:SystemStringThe name of the view to create.columnExpressionsType:System.Collections.GenericIListStringThe column expressions, this is the same

            expression syntax as calculated columns. See the[ColumnExpression](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)class for utility method in handling expressions.groupByColumnsType:System.Collections.GenericIList[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The columns to group by, may null or an empty list.

            The columns has to be part of thebaseTable.baseTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The table that the view is to be based on.baseSelectionType:[Spotfire.Dxp.DataDataSelection](T_Spotfire_Dxp_Data_DataSelection.md)The base selection that view is

            based on. This selection defines which rows of the base table should be included when calculating

            the values. May be null.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PersistentDataView Class](T_Spotfire_Dxp_Data_PersistentDataView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)