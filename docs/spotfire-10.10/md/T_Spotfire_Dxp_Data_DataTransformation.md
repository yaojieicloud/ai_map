# DataTransformation Class

| DataTransformation Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a transformation of data, when data is imported from a[DataSource](T_Spotfire_Dxp_Data_DataSource.md)it may optionally be transformed by one or more transformations. A transformation takes a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)as input and a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)as output with the transformed rows.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataTransformationMore...Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public abstract class DataTransformation : ISerializable
```

The DataTransformation type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataTransformation](M_Spotfire_Dxp_Data_DataTransformation__ctor.md) | Implements ISerializable. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataTransformation_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection. |
|   | [Name](P_Spotfire_Dxp_Data_DataTransformation_Name.md) | Gets the display name of the transformation. |
|   | [TypeId](P_Spotfire_Dxp_Data_DataTransformation_TypeId.md) | Gets the type identifier for the data source. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Connect](M_Spotfire_Dxp_Data_DataTransformation_Connect.md) | Connects to the input reader. A DataRowReader can then be retrieved from the DataTransformationConnection. |
|   | [ConnectCore](M_Spotfire_Dxp_Data_DataTransformation_ConnectCore.md) | Connects to the input reader. A DataRowReader can then be retrieved from the DataTransformationConnection. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GenerateDataHistoryCore](M_Spotfire_Dxp_Data_DataTransformation_GenerateDataHistoryCore.md) | Creates detail information for the DataTransformation. See DataHistoryBuilder for more information on how to add detailed information to the data history. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_DataTransformation_GetObjectData.md) | Implements ISerializable. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_DataTransformation_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable. |
Top
## Remarks

---
To use a transformation for transforming data create a[DataFlowBuilder](T_Spotfire_Dxp_Data_DataFlowBuilder.md)and add the transformation.
This cannot be inherited from directly, instead inherit from Spotfire.Dxp.Application.Extension.CustomDataTransformation.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataTransformation[Spotfire.Dxp.Application.ExtensionCustomDataTransformation](T_Spotfire_Dxp_Application_Extension_CustomDataTransformation.md)[Spotfire.Dxp.Data.TransformationsDataFunctionTransformation](T_Spotfire_Dxp_Data_Transformations_DataFunctionTransformation.md)[Spotfire.Dxp.Data.TransformationsExpressionTransformation](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformation.md)[Spotfire.Dxp.Data.TransformationsExpressionTransformationWrapper](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper.md)[Spotfire.Dxp.Data.TransformationsPivotTransformation](T_Spotfire_Dxp_Data_Transformations_PivotTransformation.md)[Spotfire.Dxp.Data.TransformationsUnpivotTransformation](T_Spotfire_Dxp_Data_Transformations_UnpivotTransformation.md)