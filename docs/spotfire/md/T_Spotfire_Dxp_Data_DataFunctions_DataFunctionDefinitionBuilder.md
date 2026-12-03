# DataFunctionDefinitionBuilder Class

| DataFunctionDefinitionBuilder Class | Spotfire 15.1 API Reference |
| --- | --- |
Responsible for building a[DataFunctionDefinition](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.DataFunctionsDataFunctionDefinitionBuilderNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | [Category](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_Category.md) | Gets or sets the category of the data function. |
|   | [Description](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_Description.md) | Gets or sets the description. |
|   | [DisplayName](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_DisplayName.md) | Gets or sets the display name. |
|   | [FunctionName](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_FunctionName.md) | Gets or sets the function name. |
|   | [InputParameters](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_InputParameters.md) | Gets the input parameters. |
|   | [IsValid](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_IsValid.md) | Gets a value indicating whether the builder contains enough information to build a data function definition or not. |
|   | [LibraryIdentifier](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_LibraryIdentifier.md) | Gets the library identifier of the DataFunctionDefinition to be built. |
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [LoadCustomIcon](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_LoadCustomIcon.md) | Loads a custom SVG icon for this data function from a file, using the file name as the name of the icon. |
|   | [SetCustomIcon](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder_SetCustomIcon.md) | Sets a custom SVG icon for this data function. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)