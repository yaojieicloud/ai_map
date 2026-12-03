# Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace

| Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
TheSpotfire.Dxp.Application.Visuals.ConditionalColoringnamespace contains classes to create and maintain rule based coloring for visualizations.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [CategoricalColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_CategoricalColorRule.md) | Represents a color rule for categorical coloring. |
|   | [CategoricalColorRulePropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_CategoricalColorRule_PropertyNames.md) | Contains property name constants for the public properties of CategoricalColorRule. |
|   | [ColorBreakpoint](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorBreakpoint.md) | A ColorBreakPoint is a breakpoint in a gradient or segmented continuous scale. Instances of class ColorBreakpoint are contained in a ColorBreakpointCollection, and are used by a ContinuousColorRule. |
|   | [ColorBreakpointPropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorBreakpoint_PropertyNames.md) | Contains property name constants for the public properties of ColorBreakpoint. |
|   | [ColorBreakpointCollection](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorBreakpointCollection.md) | Class ColorBreakpointCollection represents a set of breakpoints in a gradient or segmented continuous scale. A ColorBreakPointCollection contains instanses of class ColorBreakpoint, and is used to define a ContinuousColorRule. |
|   | [ColorBreakpointCollectionPropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorBreakpointCollection_PropertyNames.md) | Contains property name constants for the public properties of ColorBreakpointCollection. |
|   | [ColorByOtherExpression](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorByOtherExpression.md) | Class containing expression used to override default coloring expression. Implements the ExpressionColumn |
|   | [ColorByOtherExpressionPropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorByOtherExpression_PropertyNames.md) | Contains property name constants for the public properties of ExpressionColumn. |
|   | [Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md) | Represents a color scheme used to color a visualization. The Coloring class is a list of ColorRules. A Coloring will assign colors to values using first its rules, and if none of them match either the DefaultColor or EmptyColor will be used. |
|   | [ColoringPropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_PropertyNames.md) | Contains property name constants for the public properties of Coloring. |
|   | [ColoringCollection](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection.md) | Manages a set of Coloring instances, and mappings between CategoryKey values and Coloring instances. CrossTablePlot, TablePlot and HeatMap uses a ColoringCollection to assign colors. |
|   | [ColoringCollectionPropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_PropertyNames.md) | Contains property name constants for the public properties of ColoringCollection. |
|   | [ColoringTemplateCollection](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection.md) | Collection class used to store templates used for coloring in visualizations. In a document, the template collection can be accessed at ColoringTemplates. |
|   | [ColoringTemplateCollectionPropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_PropertyNames.md) | Contains property name constants for the public properties of ColorRule. |
|   | [ColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorRule.md) | Class ColorRule is an abstract base class for rules used to modify the color of visualization items. ColorRules are contained within a Coloring instance. |
|   | [ColorRulePropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorRule_PropertyNames.md) | Contains property name constants for the public properties of ColorRule. |
|   | [ConditionalColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionalColorRule.md) | ConditionalColorRule is a base class for rules that use a boolean condition to determine color. |
|   | [ConditionalColorRulePropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionalColorRule_PropertyNames.md) | Contains property name constants for the public properties of ConditionalColorRule. |
|   | [ContinuousColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ContinuousColorRule.md) | Represents a color rule with gradients or fixed color intervals. |
|   | [ContinuousColorRulePropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ContinuousColorRule_PropertyNames.md) | Contains property name constants for the public properties of ContinuousColorRule. |
|   | [ExpressionColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ExpressionColorRule.md) | ExpressionColorRule represents a ColorRule that uses a custom expression to define where it is applied. |
|   | [ExpressionColorRulePropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ExpressionColorRule_PropertyNames.md) | Contains property name constants for the public properties of ExpressionColorRule. |
|   | [RangeColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_RangeColorRule.md) | RangeColorRule represents a ColorRule that is used to color all values within a range. |
|   | [RangeColorRulePropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_RangeColorRule_PropertyNames.md) | Contains property name constants for the public properties of RangeColorRule. |
|   | [StringColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_StringColorRule.md) | StringColorRule represents a ColorRule that is used to color strings by comparing them to another string. |
|   | [StringColorRulePropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_StringColorRule_PropertyNames.md) | Contains property name constants for the public properties of StringColorRule. |
|   | [ThresholdColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ThresholdColorRule.md) | ThresholdColorRule represents a ColorRule that is used to color all values by how they relate to a specified threshold. |
|   | [ThresholdColorRulePropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ThresholdColorRule_PropertyNames.md) | Contains property name constants for the public properties of ThresholdColorRule. |
|   | [TopBottomColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_TopBottomColorRule.md) | TopBottomColorRule represents a ColorRule that colors the top or bottom n values. |
|   | [TopBottomColorRulePropertyNames](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_TopBottomColorRule_PropertyNames.md) | Contains property name constants for the public properties of TopBottomColorRule. |

## Structures

---

|   | Structure | Description |
| --- | --- | --- |
|   | [ConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md) | ConditionValue is used to specify values used in conditional coloring. |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [ConditionValueType](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValueType.md) | The ConditionValueType describes the type of a ConditionValue. |
|   | [IntervalMode](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_IntervalMode.md) | Appearance of the intervals between break points. |
|   | [RuleComparisonOperator](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_RuleComparisonOperator.md) | Comparison operator for usage with ThresholdColorRule instances. |
|   | [StringComparisonOperator](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_StringComparisonOperator.md) | Comparison operator for usage with StringColorRule instances. |
