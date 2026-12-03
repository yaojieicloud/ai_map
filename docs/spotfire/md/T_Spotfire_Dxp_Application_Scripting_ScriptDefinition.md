# ScriptDefinition Class

| ScriptDefinition Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a script and some metadata such as the language and formal parameters.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ScriptingScriptDefinitionNamespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [ImmutableAttribute] [NotPersistedAttribute] public sealed class ScriptDefinition : ISerializable
```

The ScriptDefinition type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Description](P_Spotfire_Dxp_Application_Scripting_ScriptDefinition_Description.md) | Gets a description of this script suitable for displaying to the user. |
|   | [Language](P_Spotfire_Dxp_Application_Scripting_ScriptDefinition_Language.md) | Gets the language of this script. |
|   | [Name](P_Spotfire_Dxp_Application_Scripting_ScriptDefinition_Name.md) | Gets the name of this script. |
|   | [Parameters](P_Spotfire_Dxp_Application_Scripting_ScriptDefinition_Parameters.md) | Gets the formal parameters of this script. |
|   | [ScriptCode](P_Spotfire_Dxp_Application_Scripting_ScriptDefinition_ScriptCode.md) | Gets the code for this script. |
|   | [WrapInTransaction](P_Spotfire_Dxp_Application_Scripting_ScriptDefinition_WrapInTransaction.md) | Gets a value indicating whether the script should be executed in a transaction or not. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Create](M_Spotfire_Dxp_Application_Scripting_ScriptDefinition_Create.md) | Creates a new instance of the ScriptDefinition class. A ScriptDefinition object created by this method will not be trusted for all users until it is saved by a member of the ScriptAuthor group. Once created, the ScriptDefinition object defines the script, but it will not be stored in the document until it is added to the ScriptManager, by calling AddScriptDefinition(ScriptDefinition), or by using the returned ScriptDefinition object to create a new HtmlTextAreaScript and calling Add(HtmlTextAreaScript) on an Scripts instance. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IsEquivalentTo](M_Spotfire_Dxp_Application_Scripting_ScriptDefinition_IsEquivalentTo.md) | Determines whether the specified ScriptDefinition, is equivalent to this instance. Equivalent is defined by: the script Name, Description, ScriptCode, Language, Parameters, WrapInTransaction are all equal. This method does not check the trusted status of the script |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [WithDescription](M_Spotfire_Dxp_Application_Scripting_ScriptDefinition_WithDescription.md) | Creates a copy of this ScriptDefinition instance with a new description. Can be chained with other .With methods. i.e. Copyvar newScriptDefinition = oldScriptDefinition.WithDescription("New Description").WithScriptCode("import System");AddLanguageTabSet("ID0EAAAGEDA"); |
|   | [WithLanguage](M_Spotfire_Dxp_Application_Scripting_ScriptDefinition_WithLanguage.md) | Creates a copy of this ScriptDefinition instance with an updated ScriptLanguage. Can be chained with other .With methods. i.e. Copyvar newScriptDefinition = oldScriptDefinition.WithName("New Name").WithLanguage(ScriptLanguage.IronPython277);AddLanguageTabSet("ID0EAAAFEDA"); |
|   | [WithName](M_Spotfire_Dxp_Application_Scripting_ScriptDefinition_WithName.md) | Creates a copy of this ScriptDefinition instance with a new name. Can be chained with other .With methods. i.e. Copyvar newScriptDefinition = oldScriptDefinition.WithName("New Name").WithScriptCode("import System");AddLanguageTabSet("ID0EAAAEEDA"); |
|   | [WithParameters](M_Spotfire_Dxp_Application_Scripting_ScriptDefinition_WithParameters.md) | Creates a copy of this ScriptDefinition instance with an updated ScriptParameterCollection. Can be chained with other .With methods. i.e. Copyvar newScriptDefinition = oldScriptDefinition.WithName("New Name").WithScriptParameters(newScriptParameterCollection);AddLanguageTabSet("ID0EAAADEDA"); |
|   | [WithScriptCode](M_Spotfire_Dxp_Application_Scripting_ScriptDefinition_WithScriptCode.md) | Creates a copy of this ScriptDefinition instance with new script code. Can be chained with other .With methods. i.e. Copyvar newScriptDefinition = oldScriptDefinition.WithName("New Name").WithScriptCode("import System");AddLanguageTabSet("ID0EAAACEDA"); |
|   | [WithWrapInTransaction](M_Spotfire_Dxp_Application_Scripting_ScriptDefinition_WithWrapInTransaction.md) | Creates a copy of this ScriptDefinition instance with an updated wrapInTransaction flag. Can be chained with other .With methods. i.e. Copyvar newScriptDefinition = oldScriptDefinition.WithName("New Name").WithWrapInTransaction(false);AddLanguageTabSet("ID0EAAABEDA"); |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Application_Scripting_ScriptDefinition_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)