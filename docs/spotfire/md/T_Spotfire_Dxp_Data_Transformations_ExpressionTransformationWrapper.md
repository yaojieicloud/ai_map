# ExpressionTransformationWrapper Class

| ExpressionTransformationWrapper Class | Spotfire 15.1 API Reference |
| --- | --- |
A wrapper for a number of simple[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s. The wrapper uses[ExpressionTransformation](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformation.md)internally. Examples include[AddCalculatedColumnTransformation](T_Spotfire_Dxp_Data_Transformations_AddCalculatedColumnTransformation.md)and[ChangeDataTypeTransformation](T_Spotfire_Dxp_Data_Transformations_ChangeDataTypeTransformation.md).
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)Spotfire.Dxp.Data.TransformationsExpressionTransformationWrapperMore...Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] public abstract class ExpressionTransformationWrapper : DataTransformation
```

The ExpressionTransformationWrapper type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataTransformation_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataTransformation_Name.md) | Gets the display name of the transformation.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [TypeId](P_Spotfire_Dxp_Data_DataTransformation_TypeId.md) | Gets the type identifier for the data source.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AsExpressionTransformation](M_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper_AsExpressionTransformation.md) | Gets a copy of the underlying ExpressionTransformation. |
|   | [Connect](M_Spotfire_Dxp_Data_DataTransformation_Connect.md) | Connects to the input reader. A DataRowReader can then be retrieved from the DataTransformationConnection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [ConnectCore](M_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper_ConnectCore.md) | Connects to the input reader. A DataRowReader can then be retrieved from the DataTransformationConnection.(Overrides[DataTransformationConnectCore(ImportContext, DataRowReader)](M_Spotfire_Dxp_Data_DataTransformation_ConnectCore.md).) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GenerateDataHistoryCore](M_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper_GenerateDataHistoryCore.md) | Creates detail information for the DataTransformation. See DataHistoryBuilder for more information on how to add detailed information to the data history.(Overrides[DataTransformationGenerateDataHistoryCore(DataHistoryBuilder)](M_Spotfire_Dxp_Data_DataTransformation_GenerateDataHistoryCore.md).) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper_GetObjectData.md) | Implements ISerializable.(Overrides[DataTransformationGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Data_DataTransformation_GetObjectData.md).) |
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
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)Spotfire.Dxp.Data.TransformationsExpressionTransformationWrapper[Spotfire.Dxp.Data.TransformationsAddCalculatedColumnTransformation](T_Spotfire_Dxp_Data_Transformations_AddCalculatedColumnTransformation.md)[Spotfire.Dxp.Data.TransformationsChangeDataTypeTransformation](T_Spotfire_Dxp_Data_Transformations_ChangeDataTypeTransformation.md)[Spotfire.Dxp.Data.TransformationsChangeNameTransformation](T_Spotfire_Dxp_Data_Transformations_ChangeNameTransformation.md)[Spotfire.Dxp.Data.TransformationsExcludeColumnsTransformation](T_Spotfire_Dxp_Data_Transformations_ExcludeColumnsTransformation.md)[Spotfire.Dxp.Data.TransformationsFilterRowsTransformation](T_Spotfire_Dxp_Data_Transformations_FilterRowsTransformation.md)[Spotfire.Dxp.Data.TransformationsNormalizationTransformation](T_Spotfire_Dxp_Data_Transformations_NormalizationTransformation.md)[Spotfire.Dxp.Data.TransformationsReplaceColumnTransformation](T_Spotfire_Dxp_Data_Transformations_ReplaceColumnTransformation.md)[Spotfire.Dxp.Data.TransformationsReplaceValuesBaseTransformation](T_Spotfire_Dxp_Data_Transformations_ReplaceValuesBaseTransformation.md)