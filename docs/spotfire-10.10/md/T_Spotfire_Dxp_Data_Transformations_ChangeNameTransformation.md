# ChangeNameTransformation Class

| ChangeNameTransformation Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)that uses an[ExpressionTransformation](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformation.md)to change the name of one or more columns.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)[Spotfire.Dxp.Data.TransformationsExpressionTransformationWrapper](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper.md)Spotfire.Dxp.Data.TransformationsChangeNameTransformationNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] public sealed class ChangeNameTransformation : ExpressionTransformationWrapper
```

The ChangeNameTransformation type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ChangeNameTransformation](M_Spotfire_Dxp_Data_Transformations_ChangeNameTransformation__ctor.md) | Initializes a new instance of the ChangeNameTransformation class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnNameExpression](P_Spotfire_Dxp_Data_Transformations_ChangeNameTransformation_ColumnNameExpression.md) | Gets or sets the expression that defines the new name of the columns. |
|   | [ColumnsToRename](P_Spotfire_Dxp_Data_Transformations_ChangeNameTransformation_ColumnsToRename.md) | Gets the columns that are renamed using the ColumnNameExpression, as a modifiable list. |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataTransformation_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataTransformation_Name.md) | Gets the display name of the transformation.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [TypeId](P_Spotfire_Dxp_Data_DataTransformation_TypeId.md) | Gets the type identifier for the data source.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AsExpressionTransformation](M_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper_AsExpressionTransformation.md) | Gets a copy of the underlying ExpressionTransformation.(Inherited from[ExpressionTransformationWrapper](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper.md).) |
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