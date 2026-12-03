# ReplaceSpecificValueTransformation Class

| ReplaceSpecificValueTransformation Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)that replaces values on specific rows, or on a single specific row.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)[Spotfire.Dxp.Data.TransformationsExpressionTransformationWrapper](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper.md)[Spotfire.Dxp.Data.TransformationsReplaceValuesBaseTransformation](T_Spotfire_Dxp_Data_Transformations_ReplaceValuesBaseTransformation.md)Spotfire.Dxp.Data.TransformationsReplaceSpecificValueTransformationNamespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(31, 0)] public sealed class ReplaceSpecificValueTransformation : ReplaceValuesBaseTransformation
```

The ReplaceSpecificValueTransformation type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ReplaceSpecificValueTransformation](M_Spotfire_Dxp_Data_Transformations_ReplaceSpecificValueTransformation__ctor.md) | Initializes a new instance of the ReplaceSpecificValueTransformation class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Column](P_Spotfire_Dxp_Data_Transformations_ReplaceValuesBaseTransformation_Column.md) | Gets the column in which values are replaced.(Inherited from[ReplaceValuesBaseTransformation](T_Spotfire_Dxp_Data_Transformations_ReplaceValuesBaseTransformation.md).) |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataTransformation_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataTransformation_Name.md) | Gets the display name of the transformation.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [NewValue](P_Spotfire_Dxp_Data_Transformations_ReplaceValuesBaseTransformation_NewValue.md) | Gets the new value.(Inherited from[ReplaceValuesBaseTransformation](T_Spotfire_Dxp_Data_Transformations_ReplaceValuesBaseTransformation.md).) |
|   | [OriginalValue](P_Spotfire_Dxp_Data_Transformations_ReplaceValuesBaseTransformation_OriginalValue.md) | Gets the original value.(Inherited from[ReplaceValuesBaseTransformation](T_Spotfire_Dxp_Data_Transformations_ReplaceValuesBaseTransformation.md).) |
|   | [RowIdentifyingColumnSignatures](P_Spotfire_Dxp_Data_Transformations_ReplaceSpecificValueTransformation_RowIdentifyingColumnSignatures.md) | Gets a copy of the list of row identifying column signatures. |
|   | [RowIdentifyingColumnValues](P_Spotfire_Dxp_Data_Transformations_ReplaceSpecificValueTransformation_RowIdentifyingColumnValues.md) | Gets a copy of the list of row identifying column values. |
|   | [TypeId](P_Spotfire_Dxp_Data_DataTransformation_TypeId.md) | Gets the type identifier for the data source.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [WarnWhenReplacingMultipleValues](P_Spotfire_Dxp_Data_Transformations_ReplaceSpecificValueTransformation_WarnWhenReplacingMultipleValues.md) | Gets a value indicating whether a warning should be shown when the transformation replaces more than one value. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AsExpressionTransformation](M_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper_AsExpressionTransformation.md) | Gets a copy of the underlying ExpressionTransformation.(Inherited from[ExpressionTransformationWrapper](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper.md).) |
|   | [Connect](M_Spotfire_Dxp_Data_DataTransformation_Connect.md) | Connects to the input reader. A DataRowReader can then be retrieved from the DataTransformationConnection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)