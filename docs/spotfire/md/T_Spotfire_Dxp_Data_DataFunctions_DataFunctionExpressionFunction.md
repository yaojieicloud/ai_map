# DataFunctionExpressionFunction Class

| DataFunctionExpressionFunction Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a data function expression function.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.DataFunctionsDataFunctionExpressionFunctionNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(39, 0)] public sealed class DataFunctionExpressionFunction : ISerializable
```

The DataFunctionExpressionFunction type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction_Description.md) | Gets the description of the function. |
|   | [MethodCategory](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction_MethodCategory.md) | Gets the method category of the function. |
|   | [Name](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction_Name.md) | Gets the name of the function. |
|   | [ReturnType](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction_ReturnType.md) | Gets the return type of the function. |
|   | [Script](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction_Script.md) | Gets the script to execute. |
|   | [Section](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction_Section.md) | Gets the section of the function. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateTERRExpressionAggregation](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction_CreateTERRExpressionAggregation.md) | Creates an aggregating expression function that will be executed using TERR when used in an expression. |
|   | [CreateTERRExpressionFunction](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction_CreateTERRExpressionFunction.md) | Creates an expression function that will be executed using TERR when used in an expression. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)