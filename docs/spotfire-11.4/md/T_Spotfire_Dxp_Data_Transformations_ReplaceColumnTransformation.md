# ReplaceColumnTransformation Class

| ReplaceColumnTransformation Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Represents a[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)that uses an[ExpressionTransformation](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformation.md)to replace an existing column with a calculated column.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)[Spotfire.Dxp.Data.TransformationsExpressionTransformationWrapper](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper.md)Spotfire.Dxp.Data.TransformationsReplaceColumnTransformationNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[SerializableAttribute] [FriendVisibleAttribute(true)] [PersistenceVersionAttribute(3, 0)] public sealed class ReplaceColumnTransformation : ExpressionTransformationWrapper
```

The ReplaceColumnTransformation type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ReplaceColumnTransformation(DataColumnSignature, String, String)](M_Spotfire_Dxp_Data_Transformations_ReplaceColumnTransformation__ctor.md) | Initializes a new instance of the ReplaceColumnTransformation class. |
|   | [ReplaceColumnTransformation(DataColumnSignature, String, String, IDataFormatter)](M_Spotfire_Dxp_Data_Transformations_ReplaceColumnTransformation__ctor_1.md) | Initializes a new instance of the ReplaceColumnTransformation class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnToReplace](P_Spotfire_Dxp_Data_Transformations_ReplaceColumnTransformation_ColumnToReplace.md) | Gets or sets the column to replace. |
|   | [Expression](P_Spotfire_Dxp_Data_Transformations_ReplaceColumnTransformation_Expression.md) | Gets or sets the expression that defines the resulting column. |
|   | [Formatter](P_Spotfire_Dxp_Data_Transformations_ReplaceColumnTransformation_Formatter.md) | Gets or sets the formatter. |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataTransformation_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataTransformation_Name.md) | Gets the display name of the transformation.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [ResultColumnName](P_Spotfire_Dxp_Data_Transformations_ReplaceColumnTransformation_ResultColumnName.md) | Gets or sets the name of the resulting column. |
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)