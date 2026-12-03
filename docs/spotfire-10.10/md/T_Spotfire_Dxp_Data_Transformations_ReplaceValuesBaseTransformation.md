# ReplaceValuesBaseTransformation Class

| ReplaceValuesBaseTransformation Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a base class for the replace value transformations.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)[Spotfire.Dxp.Data.TransformationsExpressionTransformationWrapper](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper.md)Spotfire.Dxp.Data.TransformationsReplaceValuesBaseTransformation[Spotfire.Dxp.Data.TransformationsReplaceSpecificValueTransformation](T_Spotfire_Dxp_Data_Transformations_ReplaceSpecificValueTransformation.md)[Spotfire.Dxp.Data.TransformationsReplaceValuesTransformation](T_Spotfire_Dxp_Data_Transformations_ReplaceValuesTransformation.md)Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [FriendVisibleAttribute(true)] [PersistenceVersionAttribute(31, 0)] public abstract class ReplaceValuesBaseTransformation : ExpressionTransformationWrapper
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GenerateDataHistoryCore](M_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper_GenerateDataHistoryCore.md) | Creates detail information for the DataTransformation. See DataHistoryBuilder for more information on how to add detailed information to the data history.(Inherited from[ExpressionTransformationWrapper](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper.md).) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)