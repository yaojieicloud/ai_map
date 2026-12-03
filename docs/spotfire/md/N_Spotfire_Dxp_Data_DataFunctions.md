# Spotfire.Dxp.Data.DataFunctions Namespace

| Spotfire.Dxp.Data.DataFunctions Namespace | Spotfire 15.1 API Reference |
| --- | --- |
TheSpotfire.Dxp.Data.DataFunctionsnamespace contains classes enabling function definition, function execution in a background thread, and handling of function output.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [BuiltInDataFunction](T_Spotfire_Dxp_Data_DataFunctions_BuiltInDataFunction.md) | Available built-in data functions that can be used to add new DataFunctions to the document using AddNew(String, BuiltInDataFunction) |
|   | [ColumnsOutput](T_Spotfire_Dxp_Data_DataFunctions_ColumnsOutput.md) | Represents the settings for the handling of a OutputParameter of a DataFunction. This class will add columns to an existing table when first executed and when updated it will either update those column or add new columns depending on the settings. |
|   | [ColumnsOutputPropertyNames](T_Spotfire_Dxp_Data_DataFunctions_ColumnsOutput_PropertyNames.md) | Contains property name constants for the public properties of ColumnsOutput. |
|   | [ColumnsOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_ColumnsOutputBuilder.md) | Represents a builder class for creating a ColumnsOutput for a DataFunction. Used as input in DataFunctionOutputCollection. |
|   | [DataFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md) | Represents an execution of a data function defined from a DataFunctionDefinition. |
|   | [DataFunctionPropertyNames](T_Spotfire_Dxp_Data_DataFunctions_DataFunction_PropertyNames.md) | Contains property name constants for the public properties of DataFunction. |
|   | [DataFunctionCategory](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCategory.md) | Represents the category of a data function. |
|   | [DataFunctionCollection](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCollection.md) | Represents a list of DataFunction instances. |
|   | [DataFunctionCollectionPropertyNames](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCollection_PropertyNames.md) | Contains property name constants for the public properties of DocumentNodeListBaseT. |
|   | [DataFunctionDefinition](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition.md) | Represents a definition of an data function. The definition describes the information needed to invoke the function and enough information to provide a user interface for specifying how the inputs and outputs should be handled. If the function definition represents a script it also contains the script definition. The function definition provides methods to save and load the definition from the Spotfire library. |
|   | [DataFunctionDefinitionBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder.md) | Responsible for building a DataFunctionDefinition. |
|   | [DataFunctionExecutorService](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExecutorService.md) | This is a global service that can be used to execute functions through data function executors without using the document directly. |
|   | [DataFunctionExecutorTypeIdentifiers](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExecutorTypeIdentifiers.md) | Type identifiers for function providers. |
|   | [DataFunctionExpressionFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction.md) | Represents a data function expression function. |
|   | [DataFunctionExpressionFunctionCollection](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunctionCollection.md) | This class represents a collection of data function expression functions. These functions calls data functions through the Spotfire expression language. |
|   | [DataFunctionExpressionFunctionCollectionPropertyNames](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunctionCollection_PropertyNames.md) | Contains property name constants for the public properties of DataFunctionExpressionFunctionCollection. |
|   | [DataFunctionInput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInput.md) | Defines how to retrieve the input for an InputParameter in a DataFunction. An input to a data function is an expression representing a list of columns and optionally a set of selections that can be used to define the rows that the expression should be calculated on. The expression is calculated on the intersection of all the included selections. Instances of this class is created in the DataFunctionInputCollection class. |
|   | [DataFunctionInputPropertyNames](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInput_PropertyNames.md) | Contains property name constants for the public properties of DataFunctionInput. |
|   | [DataFunctionInputCollection](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInputCollection.md) | Represents the declarations on how to retrieve the values for InputParameters in a DataFunction. |
|   | [DataFunctionInputCollectionPropertyNames](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInputCollection_PropertyNames.md) | Contains property name constants for the public properties of DataFunctionInputCollection. |
|   | [DataFunctionInvocation](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation.md) | Represents an invocation of a data function. |
|   | [DataFunctionInvocationBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocationBuilder.md) | A builder that is used to create a DataFunctionInvocation which is used as a transient object when executing the function defined by a DataFunctionDefinition using the DataFunctionExecutorService. |
|   | [DataFunctionOutput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutput.md) | The data function output mapping. |
|   | [DataFunctionOutputPropertyNames](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutput_PropertyNames.md) | Contains property name constants for the public properties of DataFunctionOutput. |
|   | [DataFunctionOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputBuilder.md) | Represents a builder for output mappings. |
|   | [DataFunctionOutputCollection](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md) | Represents the declarations on how to handle the results for OutputParameters in a DataFunction. |
|   | [DataFunctionOutputCollectionPropertyNames](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection_PropertyNames.md) | Contains property name constants for the public properties of DataFunctionOutputCollection. |
|   | [InputParameter](T_Spotfire_Dxp_Data_DataFunctions_InputParameter.md) | Represents an input parameter to a data function. |
|   | [InputParameterBuilder](T_Spotfire_Dxp_Data_DataFunctions_InputParameterBuilder.md) | Responsible for building an input parameter to a data function. |
|   | [JoinOutput](T_Spotfire_Dxp_Data_DataFunctions_JoinOutput.md) | Output mapping class for adding columns to a new table using a join. |
|   | [JoinOutputPropertyNames](T_Spotfire_Dxp_Data_DataFunctions_JoinOutput_PropertyNames.md) | Contains property name constants for the public properties of JoinOutput. |
|   | [JoinOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_JoinOutputBuilder.md) | Represents a builder class for outputmappings that add columns to a table. Used as input in DataFunctionOutputCollection. |
|   | [OutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md) | An output parameter from an data function. |
|   | [OutputParameterBuilder](T_Spotfire_Dxp_Data_DataFunctions_OutputParameterBuilder.md) | Responsible for building an input argument to a data function. |
|   | [PropertyOutput](T_Spotfire_Dxp_Data_DataFunctions_PropertyOutput.md) | Output mapping class for setting the values of properties as output. |
|   | [PropertyOutputPropertyNames](T_Spotfire_Dxp_Data_DataFunctions_PropertyOutput_PropertyNames.md) | Contains property name constants for the public properties of PropertyOutput. |
|   | [PropertyOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder.md) | Represents a builder class for outputmappings that create a new table. Used as input in DataFunctionOutputCollection. |
|   | [ReplaceDataOutput](T_Spotfire_Dxp_Data_DataFunctions_ReplaceDataOutput.md) | Output mapping class for replacing data. |
|   | [ReplaceDataOutputPropertyNames](T_Spotfire_Dxp_Data_DataFunctions_ReplaceDataOutput_PropertyNames.md) | Contains property name constants for the public properties of ReplaceDataOutput. |
|   | [ReplaceDataOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_ReplaceDataOutputBuilder.md) | Represents a builder class for outputmappings that replace a datatable. Used as input in DataFunctionOutputCollection. |
|   | [RowsOutput](T_Spotfire_Dxp_Data_DataFunctions_RowsOutput.md) | Represents the settings for the handling of a OutputParameter of a DataFunction. This class will add rows to an existing table when first executed and when updated it will either update those rows or add new rows depending on the settings. |
|   | [RowsOutputPropertyNames](T_Spotfire_Dxp_Data_DataFunctions_RowsOutput_PropertyNames.md) | Contains property name constants for the public properties of RowsOutput. |
|   | [RowsOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_RowsOutputBuilder.md) | Represents a builder class for creating a RowsOutput for a DataFunction. Used as input in DataFunctionOutputCollection. |
|   | [TableOutput](T_Spotfire_Dxp_Data_DataFunctions_TableOutput.md) | Output mapping class for adding a new table. |
|   | [TableOutputPropertyNames](T_Spotfire_Dxp_Data_DataFunctions_TableOutput_PropertyNames.md) | Contains property name constants for the public properties of TableOutput. |
|   | [TableOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_TableOutputBuilder.md) | Represents a builder class for outputmappings that create a new table. Used as input in DataFunctionOutputCollection. |

## Delegates

---

|   | Delegate | Description |
| --- | --- | --- |
|   | [DataFunctionCompletionCallback](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionCompletionCallback.md) | A delegate the is used to provide a callback for the execution of a DataFunction. |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [DataFunctionNameHandling](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionNameHandling.md) | Obsolete.Specifies how name handling should be performed for a custom data function executor. |
|   | [DataFunctionUpdateBehavior](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionUpdateBehavior.md) | The update behavior for a data function. |
|   | [ParameterType](T_Spotfire_Dxp_Data_DataFunctions_ParameterType.md) | The type of a input or output parameter of a data function. |
