# DataFunctionDefinition Class

| DataFunctionDefinition Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a definition of an data function.
The definition describes the information needed to invoke the function and enough information to provide a user interface for specifying how the inputs and outputs should be handled. If the function definition represents a script it also contains the script definition.

The function definition provides methods to save and load the definition from the Spotfire library.

## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.DataFunctionsDataFunctionDefinitionNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(8, 0)] [ImmutableAttribute] public sealed class DataFunctionDefinition : ISerializable
```

The DataFunctionDefinition type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AllowCaching](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_AllowCaching.md) | Gets a value indicating whether caching of the result of the function is allowed or not. |
|   | [Category](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_Category.md) | Gets the category of the data function. |
|   | [Description](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_Description.md) | Gets the description. |
|   | [DisplayName](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_DisplayName.md) | Gets the display name. |
|   | [FunctionName](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_FunctionName.md) | Gets the name of the function. |
|   | [InputParameters](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_InputParameters.md) | Gets the input parameters. |
|   | [IsApprovedByCurrentUser](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_IsApprovedByCurrentUser.md) | Gets a value indicating whether this data function is approved by the current Windows user. |
|   | [LibraryIdentifier](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_LibraryIdentifier.md) | Gets the identifier to the function definition as stored in the library. |
|   | [OutputParameters](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_OutputParameters.md) | Gets the output parameters. |
|   | [ServiceType](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_ServiceType.md) | Gets the type identifier for the provider responsible for executing the function. |
|   | [Settings](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_Settings.md) | Gets settings that are specific for the type of function used. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_Equals.md) | Determines whether the specified Object is equal to this instance.(OverridesObjectEquals(Object).) |
|   | [GetHashCode](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_GetHashCode.md) | Returns a hash code for this instance.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Load](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_Load.md) | Create a function definition from the library. |
|   | [Save](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_Save.md) | Updates the function definition in the library. |
|   | [SaveAs](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_SaveAs.md) | Saves the function definition as a new item in the library. |
|   | [ToString](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_ToString.md) | Returns a String that represents this instance.(OverridesObjectToString.) |
|   | [WithApprovalByCurrentUserRevoked](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_WithApprovalByCurrentUserRevoked.md) | Creates a new DataFunctionDefinition instance that is a copy of this one, but without any approval stamp of the current Windows user. The DataFunctionDefinition instance on which this method is invoked is not modified. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)