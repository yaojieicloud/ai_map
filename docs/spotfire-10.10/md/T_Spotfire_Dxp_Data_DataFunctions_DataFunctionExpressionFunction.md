# DataFunctionExpressionFunction Class

| DataFunctionExpressionFunction Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a data function expression function.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.DataFunctionsDataFunctionExpressionFunctionNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)