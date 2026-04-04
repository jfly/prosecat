{ inputs, lib, ... }:
{
  imports = [
    ./uv2nix.nix
    inputs.devshell.flakeModule
  ];

  perSystem =
    { pkgs, ... }:
    {
      uv2nix = {
        python = pkgs.python313;

        workspaceRoot = builtins.toString (
          lib.fileset.toSource {
            root = ./..;
            fileset = lib.fileset.unions [
              ../pyproject.toml
              ../uv.lock
              ../src
            ];
          }
        );
      };

      packages.tree-sitter-languages =
        let
          languages = lib.mapAttrs (name: pythonGrammar: {
            inherit pythonGrammar;
            treeSitterJson =
              {
                grammars = [ "TODO" ];
              }
              # <<< (builtins.fromJSON (builtins.readFile "${pkgs.tree-sitter-grammars.${name}.src}/tree-sitter.json"))
              .grammars;
          }) pkgs.python3Packages.tree-sitter-grammars;
        in
        pkgs.runCommand "tree-sitter-languages" { } ''
          echo '${builtins.toJSON languages.tree-sitter-python.treeSitterJson}' > $out
        '';
      # <<< pkgs.python3.pkgs.buildPythonApplication {
      # <<<   pname = "tree-sitter-languages";
      # <<<   version = "0.1.0";
      # <<<   format = "pyproject";
      # <<<   src = pkgs.writeTextDir "src/foo.py" ''hiya'';
      # <<<   # <<< dependencies = lib.mapAttrsToList (name: { pythonGrammar, ... }: pythonGrammar) languages;
      # <<<   # <<< ln -s ${languages.tree-sitter-python.treeSitterJson} $out
      # <<<   buildPhase = ''
      # <<<     echo '${builtins.toJSON languages.tree-sitter-python.treeSitterJson}' > $out
      # <<<   '';
      # <<< };
    };
}
