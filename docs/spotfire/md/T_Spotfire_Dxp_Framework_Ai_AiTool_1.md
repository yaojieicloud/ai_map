# AiToolT Class

| AiToolT Class | Spotfire 15.1 API Reference |
| --- | --- |
A generic AI tool that automatically deserializes JSON arguments into a strongly-typed

            parameter object of typeTbefore invoking the callback.

            The tool schema is auto-generated from the public properties ofT.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.AiAiTool](T_Spotfire_Dxp_Framework_Ai_AiTool.md)Spotfire.Dxp.Framework.AiAiToolTNamespace:[Spotfire.Dxp.Framework.Ai](N_Spotfire_Dxp_Framework_Ai.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class AiTool<T> : AiTool
```

##### Type Parameters
TThe parameter type whose public properties define the tool's input schema.
The AiToolT type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [AiToolT](M_Spotfire_Dxp_Framework_Ai_AiTool_1__ctor.md) | Initializes a new instance of the AiToolT class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Name](P_Spotfire_Dxp_Framework_Ai_AiTool_Name.md) | Gets the tool name.(Inherited from[AiTool](T_Spotfire_Dxp_Framework_Ai_AiTool.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Ai Namespace](N_Spotfire_Dxp_Framework_Ai.md)