# InputParameter Class

| InputParameter Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents an input parameter to a data function.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.DataFunctionsInputParameterNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(67, 0)] public sealed class InputParameter : ISerializable
```

The InputParameter type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AllowedDataTypes](P_Spotfire_Dxp_Data_DataFunctions_InputParameter_AllowedDataTypes.md) | Gets the allowed data types. |
|   | [Description](P_Spotfire_Dxp_Data_DataFunctions_InputParameter_Description.md) | Gets the description of the parameter. |
|   | [DisplayName](P_Spotfire_Dxp_Data_DataFunctions_InputParameter_DisplayName.md) | Gets the display name. |
|   | [IsOptional](P_Spotfire_Dxp_Data_DataFunctions_InputParameter_IsOptional.md) | Gets a value indicating whether the parameter is optional or not. |
|   | [Name](P_Spotfire_Dxp_Data_DataFunctions_InputParameter_Name.md) | Gets the name of the parameter. |
|   | [ParameterType](P_Spotfire_Dxp_Data_DataFunctions_InputParameter_ParameterType.md) | Gets the parameter type. |
|   | [Settings](P_Spotfire_Dxp_Data_DataFunctions_InputParameter_Settings.md) | Gets the implementation specific settings. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals](M_Spotfire_Dxp_Data_DataFunctions_InputParameter_Equals.md) | Determines whether the specified Object is equal to this instance.(OverridesObjectEquals(Object).) |
|   | [GetHashCode](M_Spotfire_Dxp_Data_DataFunctions_InputParameter_GetHashCode.md) | Returns a hash code for this instance.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IsAllowedDataType](M_Spotfire_Dxp_Data_DataFunctions_InputParameter_IsAllowedDataType.md) | Check if the data type is allowed as a data type for this parameter. |
|   | [ToString](M_Spotfire_Dxp_Data_DataFunctions_InputParameter_ToString.md) | Returns a String that represents this instance.(OverridesObjectToString.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_DataFunctions_InputParameter_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)[Spotfire.Dxp.Data.DataFunctionsDataFunctionDefinition](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition.md)