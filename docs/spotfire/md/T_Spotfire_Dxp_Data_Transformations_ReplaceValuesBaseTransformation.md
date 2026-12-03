# ReplaceValuesBaseTransformation Class

| ReplaceValuesBaseTransformation Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a base class for the replace value transformations.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)[Spotfire.Dxp.Data.TransformationsExpressionTransformationWrapper](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper.md)Spotfire.Dxp.Data.TransformationsReplaceValuesBaseTransformation[Spotfire.Dxp.Data.TransformationsReplaceSpecificValueTransformation](T_Spotfire_Dxp_Data_Transformations_ReplaceSpecificValueTransformation.md)[Spotfire.Dxp.Data.TransformationsReplaceValuesTransformation](T_Spotfire_Dxp_Data_Transformations_ReplaceValuesTransformation.md)Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(31, 0)] public abstract class ReplaceValuesBaseTransformation : ExpressionTransformationWrapper
```

The ReplaceValuesBaseTransformation type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Column](P_Spotfire_Dxp_Data_Transformations_ReplaceValuesBaseTransformation_Column.md) | Gets the column in which values are replaced. |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataTransformation_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataTransformation_Name.md) | Gets the display name of the transformation.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [NewValue](P_Spotfire_Dxp_Data_Transformations_ReplaceValuesBaseTransformation_NewValue.md) | Gets the new value. |
|   | [OriginalValue](P_Spotfire_Dxp_Data_Transformations_ReplaceValuesBaseTransformation_OriginalValue.md) | Gets the original value. |
|   | [TypeId](P_Spotfire_Dxp_Data_DataTransformation_TypeId.md) | Gets the type identifier for the data source.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AsExpressionTransformation](M_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper_AsExpressionTransformation.md) | Gets a copy of the underlying ExpressionTransformation.(Inherited from[ExpressionTransformationWrapper](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper.md).) |
|   | [Connect](M_Spotfire_Dxp_Data_DataTransformation_Connect.md) | Connects to the input reader. A DataRowReader can then be retrieved from the DataTransformationConnection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [ConnectCore](M_Spotfire_Dxp_Data_Transformations_ReplaceValuesBaseTransformation_ConnectCore.md) | Connects to the input reader. A DataRowReader can then be retrieved from the DataTransformationConnection.(Overrides[ExpressionTransformationWrapperConnectCore(ImportContext, DataRowReader)](M_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper_ConnectCore.md).) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GenerateDataHistoryCore](M_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper_GenerateDataHistoryCore.md) | Creates detail information for the DataTransformation. See DataHistoryBuilder for more information on how to add detailed information to the data history.(Inherited from[ExpressionTransformationWrapper](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper.md).) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Transformations_ReplaceValuesBaseTransformation_GetObjectData.md) | Implements ISerializable.(Overrides[ExpressionTransformationWrapperGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper_GetObjectData.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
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