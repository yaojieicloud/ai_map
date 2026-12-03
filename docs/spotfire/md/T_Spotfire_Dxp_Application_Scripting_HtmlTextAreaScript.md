# HtmlTextAreaScript Class

| HtmlTextAreaScript Class | Spotfire 15.1 API Reference |
| --- | --- |
A container for[ScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)objects and parameter values for working with JavaScript scripts in[HtmlTextArea](T_Spotfire_Dxp_Application_Visuals_HtmlTextArea.md)s. 

            This is a convenience class for use solely with the API.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ScriptingHtmlTextAreaScriptNamespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class HtmlTextAreaScript
```

The HtmlTextAreaScript type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [HtmlTextAreaScript](M_Spotfire_Dxp_Application_Scripting_HtmlTextAreaScript__ctor.md) | Initializes a new instance of the HtmlTextAreaScript class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ParameterValues](P_Spotfire_Dxp_Application_Scripting_HtmlTextAreaScript_ParameterValues.md) | Gets a copy of the parameter values. The key is the name of the parameter. The value is the value of the parameter. |
|   | [ScriptDefinition](P_Spotfire_Dxp_Application_Scripting_HtmlTextAreaScript_ScriptDefinition.md) | Gets the ScriptDefinition instance. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals](M_Spotfire_Dxp_Application_Scripting_HtmlTextAreaScript_Equals.md) | Compares this HtmlTextAreaScript with the another. Note that this method uses Equivalence for the ScriptDefinition object contained within this instance. Equivalence is defined in IsEquivalentTo(ScriptDefinition).(OverridesObjectEquals(Object).) |
|   | [GetHashCode](M_Spotfire_Dxp_Application_Scripting_HtmlTextAreaScript_GetHashCode.md) | Serves as the default hash function.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)