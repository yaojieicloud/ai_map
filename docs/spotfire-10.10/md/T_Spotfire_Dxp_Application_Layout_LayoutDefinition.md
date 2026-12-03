# LayoutDefinition Class

| LayoutDefinition Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Defines the layout structure and content to be applied within

             a[Page](T_Spotfire_Dxp_Application_Page.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.LayoutLayoutDefinitionNamespace:[Spotfire.Dxp.Application.Layout](N_Spotfire_Dxp_Application_Layout.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class LayoutDefinition
```

The LayoutDefinition type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [LayoutDefinition](M_Spotfire_Dxp_Application_Layout_LayoutDefinition__ctor.md) | Initializes a new instance of the LayoutDefinition class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Add(Visual)](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_Add.md) | Adds the specified Visual to the current section. BeginStackedSection or BeginSideBySideSection should be called prior to this. |
|   | [Add(Visual, Single)](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_Add_1.md) | Adds the specified Visual to the current section. BeginStackedSection or BeginSideBySideSection should be called prior to this. |
|   | [BeginSideBySideSection](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_BeginSideBySideSection.md) | Creates a side-by-side (vertical) section that will be used for subsequent calls to to Add(Visual) or Add(Visual, Single). The section should be ended by calling EndSection. |
|   | [BeginSideBySideSection(Single)](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_BeginSideBySideSection_1.md) | Creates a side-by-side (vertical) section that will be used for subsequent calls to to Add(Visual) or Add(Visual, Single). The section should be ended by calling EndSection. |
|   | [BeginStackedSection](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_BeginStackedSection.md) | Creates a stacked (horizontal) section that will be used for subsequent calls to Add(Visual) or Add(Visual, Single). The section should be closed by calling EndSection. |
|   | [BeginStackedSection(Single)](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_BeginStackedSection_1.md) | Creates a stacked (horizontal) section that will be used for subsequent calls to to Add(Visual) or Add(Visual, Single). The section should be closed by calling EndSection. |
|   | [EndSection](M_Spotfire_Dxp_Application_Layout_LayoutDefinition_EndSection.md) | Ends the current section. All sections must be ended. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Each BeginStackedSection/BeginSideBySideSection call splits the space available into two sections

             either vertically or horizontally. Space within a section is divided amongst the visuals that are actually 

             added so if we make five subsections and only add a visual to one of them it will take the entire space of 

             all the sections.
## Examples

---
C#
```csharp
public void TwoLevelsStartingHorizontally() { // + - + - + - + // | 1 | 2 | 3 | // + - + - + - + // | 4 | // + - - - - - + Visual v1 = new VisualMock(); Visual v2 = new VisualMock(); Visual v3 = new VisualMock(); Visual v4 = new VisualMock(); LayoutDefinition ld = new LayoutDefinition(); ld.BeginStackedSection(); ld.BeginSideBySideSection(); ld.Add(v1); ld.Add(v2); ld.Add(v3); ld.EndSection(); ld.Add(v4); ld.EndSection(); }
```

```csharp
public void ThreeLevelsStartingVertically() { // + - - - + - + - + // | | 2 | // | + - + - + // | 1 | 3 | // | + - + - + // | | 4 | 5 | // + - - - + - + - + Visual v1 = new VisualMock(); Visual v2 = new VisualMock(); Visual v3 = new VisualMock(); Visual v4 = new VisualMock(); Visual v5 = new VisualMock(); LayoutDefinition ld = new LayoutDefinition(); ld.BeginSideBySideSection(); ld.Add(v1); ld.BeginStackedSection(); ld.Add(v2); ld.Add(v3); ld.BeginSideBySideSection(); ld.Add(v4); ld.Add(v5); ld.EndSection(); ld.EndSection(); ld.EndSection(); }
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Layout Namespace](N_Spotfire_Dxp_Application_Layout.md)