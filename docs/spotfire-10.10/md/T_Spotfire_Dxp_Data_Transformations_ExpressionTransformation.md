# ExpressionTransformation Class

| ExpressionTransformation Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The expression transformation allows adding, replacing, and/or deleting columns. 

            This is generally done by supplying a column selection to work on, and, in the first two 

            cases, also providing an expression, name and, optionally, a formatter. The column selection 

            can be either a fixed set of columns, or a column search expression which will be reevaluated each time

            the transformation is executed. Use the column name symbol to refer to the columns

            selected in expressions.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)Spotfire.Dxp.Data.TransformationsExpressionTransformationNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(37, 0)] public sealed class ExpressionTransformation : DataTransformation
```

The ExpressionTransformation type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ExpressionTransformation](M_Spotfire_Dxp_Data_Transformations_ExpressionTransformation__ctor.md) | Creates the transformation. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnAdditions](P_Spotfire_Dxp_Data_Transformations_ExpressionTransformation_ColumnAdditions.md) | Gets the collection of operations that represents added columns. |
|   | [ColumnNameSymbol](P_Spotfire_Dxp_Data_Transformations_ExpressionTransformation_ColumnNameSymbol.md) | Use this in expressions and/or names to refer to the columns in a selection that this shall be applied to. |
|   | [ColumnRemovals](P_Spotfire_Dxp_Data_Transformations_ExpressionTransformation_ColumnRemovals.md) | Gets the collection of operations that represents removed columns. |
|   | [ColumnReplacements](P_Spotfire_Dxp_Data_Transformations_ExpressionTransformation_ColumnReplacements.md) | Gets the collection of operations that represents replaced columns. |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataTransformation_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataTransformation_Name.md) | Gets the display name of the transformation.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [TypeId](P_Spotfire_Dxp_Data_DataTransformation_TypeId.md) | Gets the type identifier for the data source.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [WhereClause](P_Spotfire_Dxp_Data_Transformations_ExpressionTransformation_WhereClause.md) | Gets or sets the where clause expression. The transformation will only keep rows that match this boolean expression. |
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
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)