# DataFunctionDefinitionBuilder Class

| DataFunctionDefinitionBuilder Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Responsible for building a[DataFunctionDefinition](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.DataFunctionsDataFunctionDefinitionBuilderNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class DataFunctionDefinitionBuilder
```

The DataFunctionDefinitionBuilder type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataFunctionDefinitionBuilder(DataFunctionDefinition)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder__ctor.md) | Initializes a new instance of the DataFunctionDefinitionBuilder class. |
|   | [DataFunctionDefinitionBuilder(String, TypeIdentifier)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder__ctor_1.md) | Initializes a new instance of the DataFunctionDefinitionBuilder class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AllowCaching](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_AllowCaching.md) | Gets or sets a value indicating whether caching of the result of the function is allowed or not. |
|   | [Description](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_Description.md) | Gets or sets the description. |
|   | [DisplayName](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_DisplayName.md) | Gets or sets the display name. |
|   | [FunctionName](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_FunctionName.md) | Gets or sets the function name. |
|   | [InputParameters](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_InputParameters.md) | Gets the input parameters. |
|   | [IsValid](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_IsValid.md) | Gets a value indicating whether the builder contains enough information to build a data function definition or not. |
|   | [LibraryIdentifier](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_LibraryIdentifier.md) | Gets the library identifier of the datafunction to be built. |
|   | [OutputParameters](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_OutputParameters.md) | Gets the output parameters. |
|   | [ServiceType](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_ServiceType.md) | Gets or sets the service type. |
|   | [Settings](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_Settings.md) | Gets the implementation specific settings. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Build](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_Build.md) | Build the data function definition. |
|   | [ClearLibraryIdentifier](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_ClearLibraryIdentifier.md) | Clear the library identifier for this data function definition builder. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)