# PivotTransformation Class

| PivotTransformation Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Pivots tall-skinny data into short-wide data.Pivot is based on identity columns and category columns, where each distinct identity denotes a row,

            and each distinct category, together with an aggregation method and a value column, 

            denotes a column, in a result matrix of data cells.

            Each cell is the aggregated result of all data values having the same identity and category.

            Additional transfer columns may exist, holding values aggregated by identity only, and not by category.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)Spotfire.Dxp.Data.TransformationsPivotTransformationNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public sealed class PivotTransformation : DataTransformation
```

The PivotTransformation type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [PivotTransformation](M_Spotfire_Dxp_Data_Transformations_PivotTransformation__ctor.md) | Public constructor. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CategoryColumns](P_Spotfire_Dxp_Data_Transformations_PivotTransformation_CategoryColumns.md) | Category columns values are used for grouping data into result columns. There will be an aggregated result data column for each distinct combined value of the Category columns. |
|   | [CategorySeparator](P_Spotfire_Dxp_Data_Transformations_PivotTransformation_CategorySeparator.md) | The category separator to be used when combining category values for value column names. |
|   | [IdentityColumns](P_Spotfire_Dxp_Data_Transformations_PivotTransformation_IdentityColumns.md) | Identity columns are passed through and identify each row of the result data. |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataTransformation_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataTransformation_Name.md) | Gets the display name of the transformation.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [ResultNamingExpression](P_Spotfire_Dxp_Data_Transformations_PivotTransformation_ResultNamingExpression.md) | Naming expression for the aggregated result data columns. This naming expression is a string containing a placeholder to be replaced with values during Pivot as follows: %M is replaced with the aggregation method name (empty string for None). %V is replaced with the value column name. %C is replaced with a concatenated list of category values separated by Category separator. |
|   | [SortRules](P_Spotfire_Dxp_Data_Transformations_PivotTransformation_SortRules.md) | Rules for how result columns should be sorted. See SortRule. |
|   | [TransferColumns](P_Spotfire_Dxp_Data_Transformations_PivotTransformation_TransferColumns.md) | TransferColumns are aggregated over the identity columns and stored into result transfer columns. See ColumnAggregation. |
|   | [TransferNamingExpression](P_Spotfire_Dxp_Data_Transformations_PivotTransformation_TransferNamingExpression.md) | Naming expression for the aggregated transfer result columns. This naming expression is a string containing a placeholder to be replaced with values during Pivot as follows: %A is replaced with the aggregation method name (empty string for None). %T is replaced with the transfer value column name. |
|   | [TypeId](P_Spotfire_Dxp_Data_DataTransformation_TypeId.md) | Gets the type identifier for the data source.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [ValueColumns](P_Spotfire_Dxp_Data_Transformations_PivotTransformation_ValueColumns.md) | Each value column data is aggregated over identity columns and category columns and stored into the result data columns. See ColumnAggregation. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Connect](M_Spotfire_Dxp_Data_DataTransformation_Connect.md) | Connects to the input reader. A DataRowReader can then be retrieved from the DataTransformationConnection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_DataTransformation_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
Top
## Remarks

---
If nothing but identity columns are specified, the result of this Pivot transformation 

            will be the distinct values of the identity columns.
If nothing but identity and transfer columns are specified, the result of this Pivot transformation will be an aggregation of the transfer columns over the identity columns.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)